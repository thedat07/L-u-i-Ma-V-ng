# TÀI LIỆU CÂN BẰNG GAME & CÔNG THỨC SỐ HỌC (GAME BALANCING)

## 1. Mục Tiêu Nhịp Độ Chơi (Pacing Targets)
Để giữ chân người chơi Steam vượt qua mốc 2 tiếng hoàn tiền (Refund) và tạo cảm giác cuốn hút liên tục:
- **0 – 15 phút đầu:** Người chơi mở khóa được Phòng Suối Nước Nóng, nâng cấp Lilith lên Lv.2 (mở trang phục mới) và đánh bại Boss Stage 5 (bắt giữ Aurelia).
- **15 – 45 phút tiếp theo:** Mở khóa cảnh 18+ đầu tiên (Lv.4) của Lilith và Aurelia, bắt giữ Sylvie (Stage 10).
- **2 – 4 tiếng:** Đánh bại Boss Stage 15 (Seraphina) và tiến tới Stage 25 (Victoria).
- **4 – 6 tiếng:** Mở khóa toàn bộ trang phục và cảnh 18+ của cả 6 nhân vật.

---

## 2. Bộ Công Thức Cốt Lõi (Core Formulas)

### 2.1. Chi phí nâng cấp phòng (Room Upgrade Cost)
Sử dụng hàm tăng trưởng mũ nhẹ với hệ số `1.15` để người chơi luôn cảm thấy có thể bấm nâng cấp sau vài giây chờ đợi:
$$	ext{Cost}(L) = 	ext{BaseCost} 	imes (1.15)^{L - 1}$$
- `BaseCost`: Chi phí nâng cấp tại Level 1.
- `L`: Cấp độ hiện tại của phòng.

### 2.2. Sản lượng tài nguyên mỗi giây (Production Rate)
$$	ext{Income/sec} = (	ext{BaseIncome} 	imes L) 	imes 2^{\lfloor L / 25 floor} 	imes 	ext{WaifuBuff} 	imes 	ext{FrenzyMult}$$
- Cứ mỗi **25 cấp độ** (`L = 25, 50, 75, 100...`), sản lượng của phòng đó tự động **nhân đôi (x2)**. Điều này tạo ra các "cột mốc hưng phấn" thúc đẩy người chơi cố cày thêm vài cấp cho tròn mốc.
- `WaifuBuff`: Tổng % cộng thêm từ cấp độ thân mật của tất cả nhân vật nữ đã mở khóa.
- `FrenzyMult`: `2.0` khi kích hoạt kỹ năng Demon Frenzy, `1.0` ở trạng thái bình thường.

### 2.3. Yêu cầu sức mạnh qua ải (Stage Power Requirement)
$$	ext{RequiredPower}(S) = 100 	imes (1.85)^{S - 1}$$
- `S`: Số thứ tự Stage từ `1` đến `25`.
- Tại các mốc Boss (`S = 5, 10, 15, 20, 25`), nhân thêm hệ số `1.5` để tạo thử thách nhỏ buộc người chơi nâng cấp phòng hoặc thay đồ cho nhân vật nữ.

### 2.4. Điểm thân mật yêu cầu (Affection XP Curve)
$$	ext{RequiredXP}(A) = 100 	imes (2.5)^{A - 1}$$
- `A`: Cấp độ thân mật hiện tại (`1 -> 4`).
- Cụ thể:
  - Lv.1 -> Lv.2: **100 XP** (Mở trang phục 2)
  - Lv.2 -> Lv.3: **250 XP** (Mở trang phục 3)
  - Lv.3 -> Lv.4: **625 XP** (Mở cảnh 18+ số 1)
  - Lv.4 -> Lv.5: **1,560 XP** (Mở cảnh 18+ số 2)

---

## 3. Bảng Thông Số Khởi Điểm Các Phòng (Initial Room Table)

| Tên Phòng | Tài nguyên tạo ra | Chi phí mở phòng | Base Cost (Lv.1) | Base Income / giây |
| :--- | :--- | :--- | :--- | :--- |
| **1. Quầy Pha Chế (Potion Bar)** | Gold | Miễn phí (Có sẵn) | 10 Gold | 5 Gold/s |
| **2. Suối Nước Nóng (Hot Spring)** | Lust Essence (Tim) | 500 Gold | 50 Gold | 2 Hearts/s |
| **3. Phòng Huấn Luyện (Training)** | Power (Lực chiến) | 2,500 Gold | 200 Gold | 10 Power/s |
| **4. Thư Viện Ma Thuật (Library)** | Mana | 15,000 Gold | 1,000 Gold | 15 Mana/s |
| **5. Sảnh Tiệc Quỷ Giới (Banquet)** | Gold (Cấp cao) | 100,000 Gold | 8,000 Gold | 500 Gold/s |
