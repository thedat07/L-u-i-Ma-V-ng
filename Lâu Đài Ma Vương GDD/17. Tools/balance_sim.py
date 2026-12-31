#!/usr/bin/env python3
"""Mô phỏng nhịp chơi của Lâu Đài Ma Vương.

Chạy:  python3 balance_sim.py            (in cả 2 bộ số)
Sửa số trong SOURCE / PROPOSED rồi chạy lại, sau đó chép kết quả vào
"8. Project_data/Pacing Simulation.md".

Giả định về User: chơi chủ động liên tục, mua ngay khi đủ tiền, bấm Demon Frenzy
mỗi khi hồi xong. Người chơi thật sẽ chậm hơn, nên coi kết quả là mốc nhanh nhất.
Chưa mô phỏng: Summon Altar, Prestige, Power từ trang phục.
"""

# tên: (giá mở, base cost, base income)
SOURCE = dict(
    rooms=dict(potion=(0, 10, 5), spring=(500, 50, 2), training=(2500, 200, 10),
               library=(15000, 1000, 15), banquet=(100000, 8000, 500)),
    cost_growth=1.15, power_base=100, power_growth=1.85, boss_mult=1.5,
    # Tài liệu gốc không có số Tim cho mỗi XP, tạm lấy 1 Tim = 1 XP
    heart_per_xp=(1, 1, 1, 1), heart_mult={}, sylvie_speed=1.0)

PROPOSED = dict(
    rooms=dict(potion=(0, 10, 1), spring=(10000, 1200, 2), training=(8000, 3500, 1),
               library=(150000, 40000, 15), banquet=(1500000, 50000, 1500)),
    cost_growth=1.15, power_base=100,
    boss_power={5: 1000, 10: 50000, 15: 2500000, 20: 14000000, 25: 46000000},
    heart_per_xp=(5, 25, 80, 1500),
    heart_mult=dict(Sylvie=12, Seraphina=40, Victoria=130), sylvie_speed=1.25)

XP = (100, 250, 625, 1560)              # Lv.1->2 ... Lv.4->5
BUFF = {2: .15, 3: .30, 4: 0, 5: .50}   # cộng dồn theo từng Level
CAPTURE = {5: 'Aurelia', 10: 'Sylvie', 15: 'Seraphina', 25: 'Victoria'}
SPLIT = dict(gold=.45, training=.30, spring=.20, library=.05)  # User chia Gold
FRENZY_AVG = (30 * 2 + 60) / 90         # 30s x2, rồi hồi chiêu 60s


def stage_power(c, s):
    """Power yêu cầu. Có boss_power thì nội suy đều theo cấp nhân giữa 2 mốc Boss."""
    if 'boss_power' in c:
        pts = {1: c['power_base'], **c['boss_power']}
        hi = min(k for k in pts if k >= s)
        if hi == s: return pts[s]
        lo = max(k for k in pts if k < s)
        return pts[lo] * (pts[hi] / pts[lo]) ** ((s - lo) / (hi - lo))
    return c['power_base'] * c['power_growth'] ** (s - 1) * (c['boss_mult'] if s % 5 == 0 else 1)


def simulate(c, hours=12):
    rooms, order = c['rooms'], ['spring', 'training', 'library', 'banquet']
    lv, purse = {'potion': 1}, dict.fromkeys(SPLIT, 0.0)
    fund = hearts = power = 0.0
    stage, girls, xp, log = 1, {'Lilith': 1}, {'Lilith': 0.0}, []

    def income(r):
        return rooms[r][2] * lv[r] * 2 ** (lv[r] // 25) if r in lv else 0.0

    def cost(r):
        return rooms[r][1] * c['cost_growth'] ** (lv[r] - 1)

    for t in range(int(hours * 3600)):
        mult = (1 + sum(BUFF[l] for g in girls.values() for l in range(2, g + 1))) * FRENZY_AVG
        if 'Sylvie' in girls: mult *= c['sylvie_speed']
        if 'Victoria' in girls: mult *= 2
        gold = (income('potion') + income('banquet')) * mult
        hearts += income('spring') * mult
        power += income('training') * mult

        nxt = next((r for r in order if r not in lv), None)
        if nxt:                         # để dành 35% cho phòng kế tiếp
            fund += gold * .35
            gold *= .65
            if fund >= rooms[nxt][0]:
                fund -= rooms[nxt][0]
                lv[nxt] = 1
                log.append((t, f'Mở phòng {nxt}'))
                if nxt == 'spring':
                    girls['Mochi'], xp['Mochi'] = 1, 0.0
        active = {k: v for k, v in SPLIT.items() if k == 'gold' or k in lv}
        for k, v in active.items():
            purse[k] += gold * v / sum(active.values())
        for k in active:
            while True:
                r = k if k != 'gold' else min((x for x in ('potion', 'banquet') if x in lv),
                                               key=lambda x: cost(x) / (income(x) / lv[x]))
                if purse[k] < cost(r): break
                purse[k] -= cost(r)
                lv[r] += 1

        while stage <= 25 and power >= stage_power(c, stage):
            if stage % 5 == 0:
                who = CAPTURE.get(stage)
                log.append((t, f'Thắng Boss Stage {stage}' + (f' ({who})' if who else '')))
                if who: girls[who], xp[who] = 1, 0.0
            stage += 1

        # User dồn Tim cho Lv kế tiếp rẻ nhất
        while hearts > 0:
            todo = [g for g in girls if girls[g] < 5]
            if not todo: break
            g = min(todo, key=lambda n: girls[n])
            i = girls[g] - 1
            price = c['heart_per_xp'][i] * c['heart_mult'].get(g, 1)
            use = min(hearts, (XP[i] - xp[g]) * price)
            hearts -= use
            xp[g] += use / price
            if xp[g] < XP[i] - 1e-6: break
            girls[g] += 1
            xp[g] = 0.0
            log.append((t, f'{g} đạt Lv.{girls[g]}'))
        if stage > 25 and len(girls) == 6 and min(girls.values()) == 5: break
    return log, lv, stage, girls


if __name__ == '__main__':
    for name, cfg in (('SỐ GỐC', SOURCE), ('SỐ ĐỀ XUẤT', PROPOSED)):
        log, lv, stage, girls = simulate(cfg)
        print(f'\n== {name} ==')
        for t, e in log: print(f'{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}  {e}')
        print('Level phòng cuối:', lv, '| Stage đang chờ:', min(stage, 26), '| Affection:', girls)
