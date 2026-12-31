# Pacing Simulation

> [!warning] Số gốc chạy nhanh hơn mục tiêu rất nhiều
> Với bảng số gốc, User chơi tối ưu mở gần hết nội dung trong vài phút đầu. Bộ số đề xuất kéo nhịp về gần mục tiêu.

## Kết quả

| Mốc | Mục tiêu | Số gốc | Đề xuất | Đề xuất, luôn đúng Bond Style |
|---|---|---|---|---|
| Mở phòng Hot Spring | Khoảng 10 phút | 0m22s | 7m09s | 7m09s |
| Lilith đạt Lv.2 | Tối đa 15 phút | 0m34s | 9m08s | 8m39s |
| Thắng Boss Stage 5 (Aurelia) | Khoảng 15 phút | 1m03s | 15m26s | 15m01s |
| Thắng Boss Stage 10 (Sylvie) | 15 - 45 phút | 2m00s | 40m17s | 39m10s |
| Lilith đạt Lv.4 | 15 - 45 phút | 0m59s | 30m09s | 25m11s |
| Aurelia đạt Lv.4 | 15 - 45 phút | 1m14s | 49m32s | 35m13s |
| Thắng Boss Stage 15 (Seraphina) | Khoảng 2 tiếng | 4m19s | 1h59m28s | 1h55m22s |
| Thắng Boss Stage 20 | - | 13m27s | 2h40m54s | 2h35m04s |
| Thắng Boss Stage 25 (Victoria) | Khoảng 4 tiếng | 1h34m40s | 4h07m25s | 3h59m31s |
| Mở hết nội dung | 4 - 6 tiếng | 1h34m40s | 5h34m19s | 4h50m28s |

^pacing-target

## Cách đọc

- Mô phỏng giả định User chơi liên tục, mua ngay khi đủ tiền, luôn bật Demon Frenzy. Người thật chậm hơn
- Số gốc không có giá Lust Essence, nên cột số gốc tạm tính 1 Lust Essence bằng 1 XP
- Power tính là tổng tích luỹ
- Chưa tính Summon Altar, Prestige và Power từ trang phục. Khi bật các phần này, nhịp sẽ nhanh hơn
- Đây là điểm bắt đầu cho playtest, không phải số cuối

## Chạy lại

Sửa số trong `17. Tools/balance_sim.py` rồi chạy `python3 balance_sim.py`.
