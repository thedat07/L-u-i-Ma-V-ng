# DANH SÁCH TÀI NGUYÊN SẢN XUẤT (ASSET CHECKLIST)

Tài liệu này liệt kê toàn bộ hình ảnh, âm thanh và giao diện cần chuẩn bị để một **Solo Dev** có thể hoàn thiện bản thương mại trên Steam.

---

## 1. Hình Ảnh Nhân Vật (2D Character Art) — *Ưu tiên chất lượng cao nhất*
Với **6 nhân vật nữ**, tổng khối lượng hình ảnh cần có:
- **Ảnh đứng màn hình chính (Standing Sprites):**
  - Mỗi nhân vật có **3 bộ trang phục** (Mặc định, Gợi cảm, Đồ ngủ/Hở bạo).
  - Mỗi bộ trang phục có **4 biểu cảm khuôn mặt** tách lớp (Bình thường, Cười nháy mắt, Đỏ mặt xấu hổ, Phấn khích/Rên rỉ).
  - *Tổng cộng:* 6 nhân vật × 3 trang phục = 18 bộ sprite (có thể dùng Live2D hoặc Spine để làm hiệu ứng thở và nhún nhảy khi chạm).
- **Tranh Cảnh 18+ (Event CGs):**
  - Mỗi nhân vật có **2 tranh CG đặc biệt** (mở ở Lv.4 và Lv.5).
  - Mỗi tranh CG nên có 2–3 biến thể biểu cảm hoặc góc nhìn (Animation lặp ngắn càng tốt).
  - *Tổng cộng:* **12 tranh CG chính** (đây là giá trị cốt lõi khiến người chơi mua game).
- **Nhân vật Chibi (Quản lý lâu đài):**
  - 6 nhân vật dạng chibi nhỏ (kích thước khoảng 128x128px) với 2 khung hình chuyển động đơn giản (nhún nhảy tại chỗ).

---

## 2. Hình Ảnh Bối Cảnh & Môi Trường (Backgrounds)
- **1 Bối cảnh chính (1920x1080px):** Đại sảnh Lâu đài Ma Vương phong cách Gothic (tông tím, hồng cánh sen, ánh nến vàng).
- **5 Trạm/Phòng chức năng nhỏ:** Quầy pha chế, Suối nước nóng, Khu tập luyện, Thư viện ma thuật, Sảnh tiệc (vẽ theo góc nhìn chéo Isometric để đặt vào nửa trái màn hình).
- **1 Bối cảnh Harem Gallery:** Phòng trưng bày sang trọng để xem lại tranh.

---

## 3. Giao Diện Người Dùng (UI Elements)
- **Hệ thống khung kính mờ (Glassmorphism Panels):** Tông màu tím đậm viền vàng kim loại.
- **Bộ Icon tài nguyên (64x64px):** Đồng xu Vàng, Giọt Mana xanh, Trái tim hồng (Lust Essence), Thanh kiếm/Khiên (Power).
- **Các nút bấm chính:** Nút Upgrade, Nút Touch/Interact, Nút Gift/Talk, Nút kỹ năng Demon Frenzy x2, Thanh tiến độ Stage Raid.
- **Tư liệu trang cửa hàng Steam (Store Assets - Bắt buộc):**
  - Header Capsule (460x215px)
  - Small Capsule (231x87px)
  - Main Capsule (616x353px)
  - Vertical Capsule (374x448px)
  - Tối thiểu 5 ảnh chụp màn hình (Screenshots 1920x1080px — *lưu ý phải che chắn ở mức 16+*).

---

## 4. Âm Thanh & Giọng Nói (Audio & Voice)
- **Nhạc nền (BGM - 3 bản):**
  - 1 bản nhạc nền lâu đài nhẹ nhàng, huyền bí (vòng lặp chính).
  - 1 bản nhạc sôi động khi kích hoạt kỹ năng *Demon Frenzy x2* hoặc đánh Boss.
  - 1 bản nhạc êm dịu, lãng mạn trong màn hình *Harem Gallery*.
- **Hiệu ứng âm thanh (SFX):** Tiếng bấm nút, tiếng tiền vàng rơi leng keng, tiếng nâng cấp thành công, tiếng tim đập, tiếng pháo hoa khi bắt giữ được Nữ Anh Hùng.
- **Lồng tiếng nhân vật (Voice Acting - Rất nên có):** Chỉ cần thuê diễn viên lồng tiếng (hoặc dùng thư viện giọng anime bản quyền) thu âm các câu cảm thán ngắn (2–3 giây) cho mỗi nhân vật khi được chạm vào, khi lên cấp thân mật và trong cảnh 18+.
