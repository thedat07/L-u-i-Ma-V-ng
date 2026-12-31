const { Plugin, MarkdownView, MarkdownRenderChild } = require("obsidian");

const HEADING = "Mục lục";

// Khối ```toc``` : tự dựng Mục lục từ các heading sau "# 1." của file.
class TocBlock extends MarkdownRenderChild {
  constructor(plugin, el, sourcePath) {
    super(el);
    this.plugin = plugin;
    this.sourcePath = sourcePath;
  }
  onload() {
    this.render();
    this.registerEvent(
      this.plugin.app.metadataCache.on("changed", (file) => {
        if (file.path === this.sourcePath) this.render();
      })
    );
  }
  render() {
    const el = this.containerEl;
    el.empty();
    const file = this.plugin.app.vault.getAbstractFileByPath(this.sourcePath);
    const cache = file && this.plugin.app.metadataCache.getFileCache(file);
    const hs = (cache && cache.headings) || [];

    // Spec: có "# 1." -> lấy các section "#" sau "# 1." (Tổng quan + Mục lục bị bỏ qua)
    // File khác (vd Formular): không có "# 1." -> lấy mọi heading "##" trở xuống, trừ chính "Mục lục"
    const i1 = hs.findIndex((x) => x.level === 1 && /^1\.\s*Tổng quan/.test(x.heading.trim()));
    let list, base;
    if (i1 >= 0) {
      let start = hs.findIndex((h, i) => h.level === 1 && i > i1);
      if (start < 0) start = hs.length;
      list = hs.slice(start);
      base = 1;
    } else {
      list = hs.filter((h) => h.heading.trim() !== HEADING);
      // bỏ dòng tiêu đề "# Tên file" nếu là heading cấp 1 duy nhất ở đầu file
      if (list.length && list[0].level === 1 && list.filter((h) => h.level === 1).length === 1) list = list.slice(1);
      base = list.length ? Math.min(...list.map((h) => h.level)) : 1;
    }
    const tree = [];
    for (const h of list) {
      const node = { h, kids: [] };
      const d = h.level - base;
      if (d === 0 || !tree.length) tree.push(node);
      else if (d === 1) tree[tree.length - 1].kids.push(node);
      else if (d >= 2) {
        const p = tree[tree.length - 1].kids;
        if (p.length) p[p.length - 1].kids.push(node);
        else p.push(node);
      }
    }
    if (!tree.length) {
      el.createEl("div", { cls: "toc-empty", text: "Chưa có heading sau # 1." });
      return;
    }
    const ul = el.createEl("ul", { cls: "toc-tree" });
    tree.forEach((n) => this.renderNode(ul, n));
  }
  renderNode(parent, node) {
    const li = parent.createEl("li");
    if (node.kids.length) {
      const det = li.createEl("details", { attr: { open: "" } });
      const sum = det.createEl("summary");
      this.link(sum, node.h);
      const ul = det.createEl("ul");
      node.kids.forEach((k) => this.renderNode(ul, k));
    } else {
      this.link(li, node.h);
    }
  }
  link(parent, h) {
    const a = parent.createEl("a", { cls: "toc-link", text: h.heading, href: "#" });
    a.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      this.plugin.jumpToLine(h.position.start.line, h.heading);
    });
  }
}

module.exports = class TocJumpButton extends Plugin {
  onload() {
    this.registerMarkdownCodeBlockProcessor("toc", (source, el, ctx) => {
      ctx.addChild(new TocBlock(this, el, ctx.sourcePath));
    });

    const refresh = () => this.refresh();
    this.registerEvent(this.app.workspace.on("layout-change", refresh));
    this.registerEvent(this.app.workspace.on("active-leaf-change", refresh));
    this.registerEvent(this.app.workspace.on("file-open", refresh));
    this.registerEvent(this.app.metadataCache.on("changed", refresh));
    this.app.workspace.onLayoutReady(refresh);
  }

  onunload() {
    document.querySelectorAll(".toc-jump-btn").forEach((el) => el.remove());
  }

  findHeading(file, text) {
    if (!file) return null;
    const cache = this.app.metadataCache.getFileCache(file);
    return (cache && cache.headings && cache.headings.find((x) => x.heading.trim() === text)) || null;
  }

  // Cuộn tới 1 dòng heading của file đang mở, chỉ tô sáng dòng heading đó
  jumpToLine(line, text) {
    const view = this.app.workspace.getActiveViewOfType(MarkdownView);
    if (!view) return;
    view.setEphemeralState({ line });
    if (view.getMode() === "source" && view.editor) {
      view.editor.setCursor({ line, ch: 0 });
      view.editor.scrollIntoView({ from: { line, ch: 0 }, to: { line, ch: 0 } }, true);
    }
    setTimeout(() => this.flash(view, text), 150);
  }

  flash(view, text) {
    const sel = view.getMode() === "preview"
      ? ".markdown-preview-view h1, .markdown-preview-view h2, .markdown-preview-view h3"
      : ".cm-line.HyperMD-header";
    const el = Array.from(view.containerEl.querySelectorAll(sel))
      .find((e) => e.textContent.replace(/^#+\s*/, "").trim() === text.trim());
    if (!el) return;
    el.classList.add("toc-jump-flash");
    setTimeout(() => el.classList.remove("toc-jump-flash"), 1200);
  }

  refresh() {
    this.app.workspace.getLeavesOfType("markdown").forEach((leaf) => {
      const view = leaf.view;
      if (!(view instanceof MarkdownView)) return;
      const host = view.containerEl.querySelector(".view-content");
      if (!host) return;
      let btn = host.querySelector(":scope > .toc-jump-btn");

      if (!this.findHeading(view.file, HEADING)) {
        if (btn) btn.remove();
        return;
      }
      if (btn) return;

      btn = host.createEl("button", { cls: "toc-jump-btn", text: "☰ " + HEADING });
      btn.setAttr("aria-label", "Nhảy tới " + HEADING);
      btn.addEventListener("click", () => {
        if (this.app.workspace.getActiveViewOfType(MarkdownView) !== view) {
          this.app.workspace.setActiveLeaf(leaf, { focus: true });
        }
        const h = this.findHeading(view.file, HEADING);
        if (h) this.jumpToLine(h.position.start.line, HEADING);
      });
    });
  }
};
