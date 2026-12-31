# Metrics Core Gameplay

Dùng cho playtest và Demo. Game bán một lần nên chỉ đo những gì trả lời được câu hỏi thiết kế. Nếu gửi dữ liệu ra ngoài thì phải xin User đồng ý.

| Event | Khi nào | Param | Trả lời câu hỏi |
|---|---|---|---|
| `tutorial_step` | Xong mỗi bước | `step`, `play_sec` | User bỏ ở bước nào |
| `room_open` | Mở phòng | `room_id`, `play_sec` | Nhịp mở phòng có đúng mục tiêu |
| `room_milestone` | Mỗi 25 Level | `room_id`, `level`, `play_sec` | Phòng nào bị bỏ quên |
| `boss_clear` | Thắng Boss | `stage`, `play_sec`, `wait_sec` | Chờ Boss có quá lâu |
| `affection_up` | Lên Level | `char_id`, `level`, `play_sec` | Ai được yêu thích nhất |
| `frenzy_use` | Mỗi 10 lần dùng | `count` | Có mỏi vì phải bấm không |
| `session_end` | Thoát | `play_sec`, `stage` | User dừng ở đâu |

## Chỉ số cần nhìn

| Chỉ số | Mục tiêu |
|---|---|
| Tới Boss Stage 5 trong Demo | (TBD) sau playtest đầu |
| Thời gian tới từng mốc | [[Pacing Simulation#^pacing-target]] |
| Wishlist trước phát hành | 3.000 tới 5.000 |
