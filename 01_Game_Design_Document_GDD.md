# TÀI LIỆU THIẾT KẾ GAME (GDD)
## Tên dự án (Dự kiến): Demon Lord's Harem Tycoon / Lâu Đài Ma Vương

---

## 1. Tổng Quan Dự Án (Game Overview)
- **Thể loại:** Arcade Idle Tycoon + Harem Dating Sim / Collection (18+ / NSFW).
- **Nền tảng:** PC (Steam — Windows / macOS).
- **Định hướng độ tuổi:** 18+ (Bản gốc Steam mức 16+ Ecchi + Patch/DLC miễn phí mở khóa nội dung 18+).
- **Phong cách đồ họa:** 2D Anime bóng bẩy (nhân vật trưng bày & tranh CG/Live2D) kết hợp Chibi 2D góc nhìn từ trên xuống (khu vực quản lý lâu đài).
- **Quy mô phát triển:** Solo Developer (1 người).
- **Thời lượng chơi dự kiến:** 4 – 8 tiếng chơi chủ động để mở khóa toàn bộ nội dung chính.

---

## 2. Ý Tưởng Cốt Lõi & Bối Cảnh (Concept & Setting)
### 2.1. Câu chuyện nền (Hook)
Người chơi vào vai **Ma Vương** vừa thức tỉnh sau giấc ngủ ngàn năm trong tòa lâu đài đổ nát và cạn kiệt ma lực. Để khôi phục ngai vàng, bạn phải xây dựng lại các cơ sở kinh doanh kỳ ảo trong lâu đài, thu phục các nữ thuộc hạ quỷ giới và đánh bại, "cảm hóa" các nữ anh hùng loài người kéo đến chinh phạt.

### 2.2. Trải nghiệm cốt lõi (Core Experience)
Trò chơi mang lại cảm giác thỏa mãn kép:
1. **Thỏa mãn tăng trưởng (Tycoon):** Nhìn các con số tài nguyên tăng vọt theo cấp số nhân và lâu đài ngày càng lộng lẫy.
2. **Thỏa mãn chinh phục & sưu tầm (Harem):** Dùng tài nguyên cày được để tặng quà, chạm tương tác, thay đổi trang phục hở hang dần và mở khóa các cảnh 18+ độc quyền của từng nhân vật nữ.

---

## 3. Vòng Lặp Gameplay (Core Gameplay Loop)
Toàn bộ trải nghiệm chơi diễn ra trên một màn hình ngang (16:9) duy nhất, chia làm 3 bước lặp lại liên tục:

### Bước 1: Nâng cấp phòng ốc & Đẻ tài nguyên (Bên trái màn hình)
- Lâu đài có các trạm/phòng chức năng hoạt động tự động mỗi giây.
- Người chơi dùng chuột bấm nút **UPGRADE** để tăng cấp từng phòng.
- Khi đạt các mốc cấp độ quan trọng (Lv.25, Lv.50, Lv.100, Lv.250...), tốc độ sản xuất nhân đôi và ngoại hình chibi của nhân vật đứng phòng đó thay đổi gợi cảm hơn.
- **Kỹ năng chủ động (`DEMON FRENZY x2`):** Bấm kích hoạt để nhân đôi toàn bộ tốc độ đẻ tài nguyên trong 30 giây (hồi chiêu 60 giây).

### Bước 2: Đẩy ải tự động & Bắt giữ Nữ Anh Hùng (Thanh trên cùng)
- Thanh **Stage Raid (1 -> 25)** tự động chạy dựa trên chỉ số **Power (Sức mạnh)** của lâu đài.
- Cứ đến các mốc Boss (**Stage 5, 10, 15, 20, 25**), một Nữ Anh Hùng loài người sẽ xuất hiện tấn công.
- Nếu `Power Lâu Đài >= Power Boss`, người chơi tự động chiến thắng, màn hình hiện thông báo **HEROINE CAPTURED!** và đưa cô gái đó vào danh sách sở hữu. Nếu chưa đủ lực chiến, thanh tiến độ dừng ở 99% chờ người chơi nâng cấp thêm phòng.

### Bước 3: Tương tác, Thay đồ & Mở khóa cảnh 18+ (Bên phải màn hình)
- Người chơi chọn một nhân vật nữ bất kỳ để hiển thị cận cảnh ở nửa phải màn hình.
- Tiêu tốn tài nguyên **Lust Essence (Tim hồng)** để bấm nút **TOUCH / INTERACT** (chạm trực tiếp lên nhân vật) hoặc **GIFT / TALK** (tặng quà, trò chuyện).
- Nhân vật phản ứng bằng biểu cảm đỏ mặt, chuyển động nhún nhảy và lời thoại, đồng thời tăng thanh **Affection Level (Cấp độ thân mật từ Lv.1 đến Lv.5)**:
  - **Đạt Lv.2:** Mở khóa trang phục bậc 2 (Hở hang hơn) + Tăng **+15%** thu nhập toàn lâu đài.
  - **Đạt Lv.3:** Mở khóa trang phục bậc 3 (Đồ ngủ / Xuyên thấu) + Tăng **+30%** thu nhập toàn lâu đài.
  - **Đạt Lv.4:** Mở khóa **Cảnh 18+ số 1 (CG / Animation)** trong Harem Gallery.
  - **Đạt Lv.5 (Max):** Mở khóa **Cảnh 18+ đặc biệt (Hardcore / Uncensored)** trong Harem Gallery + Tăng **+50%** thu nhập toàn lâu đài.

---

## 4. Hệ Thống Tài Nguyên & Kinh Tế (Economy & Resources)
| Tên tài nguyên | Nguồn tạo ra | Mục đích sử dụng |
| :--- | :--- | :--- |
| **Gold (Vàng)** | Phòng Quầy Pha Chế (Potion Bar) & các phòng cơ bản | Dùng để nâng cấp cấp độ (Level) của tất cả các phòng trong lâu đài. |
| **Mana (Ma lực)** | Phòng Nghiên Cứu Phép Thuật / Lò Rèn | Dùng để mở khóa phòng mới và quay Tế Đàn Triệu Hồi (Summon Altar). |
| **Lust Essence (Tim hồng)** | Phòng Suối Nước Nóng (Demonic Hot Spring) | Dùng để bấm Touch / Gift tăng điểm thân mật (Affection) cho các nhân vật nữ. |
| **Power (Sức mạnh)** | Phòng Huấn Luyện (Knight Training) & Trang phục nhân vật | Quyết định tốc độ chạy thanh Stage và điều kiện đánh bại Boss Nữ Anh Hùng. |

---

## 5. Các Tính Năng Mở Rộng (Meta & Replayability)
- **Harem Gallery:** Thư viện lưu trữ toàn bộ tranh CG, hoạt ảnh 18+, trang phục và đoạn hội thoại đã mở khóa. Cho phép người chơi xem lại, phóng to và tắt giao diện (Hide UI) bất cứ lúc nào.
- **Summon Altar (Tế đàn triệu hồi):** Dùng Mana dư thừa để quay gacha nhận phụ kiện trang phục, vật phẩm tăng tốc sản xuất hoặc mảnh ghép mở khóa nhân vật ẩn.
- **Prestige / Tái Thiết Lâu Đài (New Game+):** Sau khi vượt qua Stage 25, người chơi có thể reset tiến độ phòng ốc để nhận **Điểm Ma Vương**, giúp nhân tốc độ kiếm tiền lên gấp 10 lần và mở khóa độ khó cao hơn.
