# Game Formular

Mọi công thức của game nằm ở đây, spec chỉ link tới.

## 1. Phòng

`Cost(L) = Base Cost × 1.15 ^ (L - 1)` ^room-cost

- Giá nâng từ Level L lên L + 1. Nguồn: tài liệu gốc 03.

`Income/s = Base Income × L × 2 ^ floor(L / 25) × Waifu Buff × Character Mult × Frenzy Mult × Prestige Mult` ^room-income

- Frenzy Mult: 2 khi Demon Frenzy có hiệu lực, còn lại là 1
- Character Mult: tích các buff riêng của nhân vật ở [[Affection Data#^character-buff|Buff nhân vật]]
- Nguồn: tài liệu gốc 03. Character Mult và Prestige Mult tách riêng là đề xuất.

## 2. Affection

`Required XP(A) = 100 × 2.5 ^ (A - 1)` ^affection-xp

- A: Level hiện tại, 1 tới 4. Kết quả 100, 250, 625, 1.560 (số cuối làm tròn từ 1.562,5). Nguồn: tài liệu gốc 03.

`XP nhận = XP gốc × Bond Bonus` ^bond-xp

- Bond Bonus: 1,5 khi User chơi đúng Bond Style, còn lại là 1. Không có phạt. Xem [[2.4 Bond Style]]. Đề xuất.

`Waifu Buff = 1 + tổng buff của mọi Level mà mọi nhân vật đã đạt` ^waifu-buff

- Một nhân vật Lv.5 cho 15% + 30% + 50% = 95%. Đủ 6 nhân vật là x6,7. Cách cộng dồn là đề xuất.

## 3. Stage

`Required Power(S) = P1 × (P2 / P1) ^ ((S - S1) / (S2 - S1))` ^stage-power

- S1, P1: Stage và Power của mốc liền trước. S2, P2: của mốc Boss kế tiếp
- Mốc ở [[Stage Data#^stage-config|Config Stage]], gồm Stage 1 và 5 Boss. Đây là đề xuất
- Công thức gốc: `100 × 1.85 ^ (S - 1)`, Boss nhân thêm 1,5

## 4. Prestige

`Prestige Mult(n) = 10 × 2 ^ (n - 1)` ^prestige-mult

- n: số lần đã Prestige, n = 0 thì hệ số là 1. x10 của lần đầu theo tài liệu gốc, các lần sau là đề xuất.
