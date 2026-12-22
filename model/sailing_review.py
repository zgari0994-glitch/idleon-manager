"""Sailing path to boat Lv 400 (T271, Claude's review, A: Zack 12-21). Computed every pull, no hand numbers.
Costs = Toolbox getBoatUpgradeCostAt (checked against corgan's own costs on every boat; a mismatch stops the script).
Income, tier odds, artifact finds = corgan's results/corgan/sailing.json. Trades = Toolbox getFutureTrades on the save.
Boat numbers are 1-20 (save index + 1), captains are letters. Zack's own Nov 30 plan stays in model/sail400.py.
Run: python3 model/sailing_review.py -> model/sailing_review.json (read by model/review.py)."""
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo
from data import load, DataMissing

ROOT = Path(__file__).resolve().parent.parent
ET = ZoneInfo('America/New_York'); SLOT = 21600


def cost(ty, v):
    if ty == 0: return (5 + 4 * v) * (1.17 - .12 * v / (v + 200)) ** v
    if ty % 2: return (5 + 2 * v) * (1.15 - .1 * v / (v + 200)) ** v
    return (2 + v) * (1.12 - .07 * v / (v + 200)) ** v


def when(ts): return datetime.fromtimestamp(ts, ET).strftime('%a %b %-d %-I %p')


def build():
    D = load(); sa = D.system('sailing')
    s = json.load(open(ROOT / 'results/corgan/sailing.json'))
    isl = [i['name'].replace('_', ' ') for i in sa['optimizer']['islands']]
    item = lambda k: 'Gold Bars' if k == 0 else f"{isl[(k - 1) // 2]} {'common' if k % 2 else 'rare'} loot"
    pile = [float(p['amount']) for p in sa['lootPile']]
    R = {(r['boat'], r['stat']): r['cost'] for r in s['ship_levels']}
    disc = {round(c['cost'] / cost(c['type'], c['level']), 4) for c in R.values()}
    if len(disc) != 1: raise ValueError(f'boat cost formula no longer matches corgan: {disc}')
    disc = disc.pop()
    boats = [{'boat': i, 'level': b['lootLevel'] + b['speedLevel'], 'loot': b['lootLevel'], 'speed': b['speedLevel']} for i, b in enumerate(sa['boats'])]
    # income: chest value by tier, share of it kept at each minimum chest setting
    val = {}
    for q in s['odds']['per_tier']:
        c = q['payout']['currencies']; val[q['tier']] = {k: c[k]['expectedValuePerHour'] for k in ('gold', 'primary', 'rare')}
    tot = sum(sum(v.values()) for v in val.values())
    now_t, rec_t = s['defaults']['minimum_tier'], s['overview']['window_recommendation']['tier']
    keep = lambda t: sum(sum(v.values()) for k, v in val.items() if k >= t) / tot
    T = {f['boatIdx']: f for f in s['fleet']}; fleet = sum(f['treasurePerHour'] for f in T.values())
    cap = 60 / s['overview']['minimum_travel']['minutes']
    near = lambda b, x=1: T[b]['treasurePerHour'] / T[b]['timing']['tripsPerHour'] * min(cap, T[b]['timing']['tripsPerHour'] * x)
    big = sorted((b['boat'] for b in boats if b['level'] >= 400), key=lambda b: -T[b]['treasurePerHour'])
    hauler, finder = big[0], (big[1] if len(big) > 1 else None)
    prim = sum(v['primary'] for v in val.values()) / fleet; rare = sum(v['rare'] for v in val.values()) / fleet
    haul = T[hauler]['treasurePerHour'] / T[hauler]['timing']['tripsPerHour'] * cap   # nearer islands: hauler at the trip-time floor
    rate = {'c': haul * prim * keep(rec_t), 'r': haul * rare * keep(rec_t)}
    # trades (6h slots); the list starts at the save's slot
    seed = int(D.get('account.timeAway.GlobalTime') // SLOT); save_ts = D.get('account.timeAway.GlobalTime')
    trades = []
    for i, x in enumerate(sa['trades']):
        k = int(x['rawName'][5:])
        trades.append({'ts': (seed + i) * SLOT, 'start': when((seed + i) * SLOT), 'end': when((seed + i + 1) * SLOT), 'item': item(k), 'k': k,
                       'give': x['lootItemCost'], 'gold': x['moneyValue'], 'have': pile[k], 'ok': pile[k] >= x['lootItemCost']})
    now = max(datetime.now(timezone.utc).timestamp(), save_ts); floor = float(sa['boats'][0]['loot']['value'])
    live = [t for t in trades if t['ts'] + SLOT > now + 3600]
    # after the 40 known slots the same list is assumed to repeat (estimate, only matters for far-off boats)
    slots = sorted((max(0, (t['ts'] + r * len(trades) * SLOT - now) / 3600), t['k']) for r in range(6) for t in live)
    EDGE = isl.index('The Edge'); ek = 1 + 2 * EDGE
    ratio = {t['k']: t['gold'] / t['give'] for t in trades}

    def gold_curve(edge_h):
        """Gold banked over time if the hauler sits at The Edge for edge_h hours first. Each trade takes 20% of the stack, repeatable until it is empty."""
        p, g, out_ = dict(enumerate(pile)), pile[0], [(0, pile[0])]; last = 0
        for h, k in slots:
            d = max(0, min(h, edge_h) - min(last, edge_h)); p[ek] += d * rate['c']; p[ek + 1] += d * rate['r']; last = h
            give = max(.2 * p[k], floor)
            n_ = int(p[k] / give + 1e-9)   # game code: no one-per-window limit, the price is fixed at map load, so 5 clicks empty the stack
            p[k] -= n_ * give; g += n_ * give * ratio[k]
            out_.append((h, g))
        return out_
    curves = {e: gold_curve(e) for e in range(0, 721, 8)}

    def gold_time(need, e):
        return next((h for h, g in curves[e] if g >= need), 1e9)
    # hours to 400 per boat: how many levels go in speed vs loot, and how long the hauler farms trade stock at The Edge first
    out = []
    for b in boats:
        if b['level'] >= 400: continue
        L, S = R[b['boat'], 'loot'], R[b['boat'], 'speed']; need = 400 - b['level']; best = None
        for ns in range(need + 1):
            g = {}
            for c, st, n in ((L, b['loot'], need - ns), (S, b['speed'], ns)):
                g[c['type']] = g.get(c['type'], 0) + sum(cost(c['type'], st + j) for j in range(n)) * disc
            h_isl = sum(max(0, v - pile[k]) / rate['c' if k % 2 else 'r'] for k, v in g.items() if k)
            for e in (curves if g.get(0) else [0]):
                h = max(gold_time(g.get(0, 0), e), e + h_isl)
                if best is None or h < best['hours'] - 1e-6:
                    best = {'hours': h, 'edge_h': e, 'island_h': h_isl, 'loot_to': b['loot'] + need - ns, 'speed_to': b['speed'] + ns, 'needs': {item(k): v for k, v in g.items() if v},
                            'islands': [isl[(k - 1) // 2] for k, v in g.items() if k and v > pile[k]]}
        out.append({**b, **best, 'days': best['hours'] / 24})
    out.sort(key=lambda x: x['hours'])
    n = out[0] if out else None
    best_isl = s['artifacts']['by_island'][0]
    F = lambda f: f['artifactFindsPerHour']
    # next trade worth taking that can be paid now
    lvl_now = sorted((b['level'] for b in boats), reverse=True)
    # gold level-ups the next payable trade buys on the next boat
    trips = lambda t: int(t['have'] / t['give'] + 1e-9)
    up = next((t for t in live if t['ok'] and n and R[n['boat'], 'loot']['type'] == 0 and pile[0] + trips(t) * t['gold'] >= cost(0, n['loot']) * disc), None)   # big enough for a level on the next boat
    up_all = trips(up) * up['gold'] if up else 0
    buys, g = 0, pile[0] + up_all
    if n:
        while R[n['boat'], 'loot']['type'] == 0 and g >= cost(0, n['loot'] + buys) * disc: g -= cost(0, n['loot'] + buys) * disc; buys += 1
    # last Edge trade inside the farming window = when the hauler moves on
    edge_last = next((when(x['ts']) for x in reversed(live) if n and x['k'] in (ek, ek + 1) and x['gold'] > 1e12 and (x['ts'] - now) / 3600 <= (n['edge_h'] if n['island_h'] else n['hours'] + 1)), None)
    on = sa['captainsOnBoats']; T4 = lambda v: f"{v / 1e12:.1f}T"
    # upgrades corgan's cheapest-first list would buy that eat the trade stock, the next boat's loot, or its gold
    hold = {0, ek} | ({k for k in range(1, 35) if n and item(k) in n['needs']})
    skip = sorted({b + 1 for (b, st), c in R.items() if c['type'] in hold and n and b != n['boat'] and cost(c['type'], boats[b][st]) * disc <= pile[c['type']]})
    return {'snapshot': D.stamp, 'corgan_save': s['snapshot'], 'save_utc': s['save_utc'], 'edge_last': edge_last, 'skip_boats': ', '.join(map(str, skip)) or 'none',
            'gold_x': up_all / pile[0], 'trade_clicks': trips(up) if up else 0, 'trade_gold_T': T4(up_all) if up else '', 'next_level': n['level'] if n else None, 'next_loot_to': n['loot_to'] if n else None,
            'next_speed_to': n['speed_to'] if n else None, 'next_days': n['days'] if n else None, 'finder_x': F(best_isl) / next(F(x) for x in s['artifacts']['by_island'] if x['island'] == s['fleet'][0]['islandIdx']),
            'trade_item': up['item'] if up else None, 'trade_look': {29: 'blue ring', 30: 'green ring', 28: 'stone music note'}.get(up['k'], up['item']) if up else None, 'trade_start': up['start'] if up else None, 'trade_end': up['end'].split(' ', 3)[-1] if up else None,
            'after_edge': f"then move it to {n['islands'][0]}" if n and n['islands'] else 'which should pay for the last levels',
            'curve_check': [(round(h), round(g / 1e12, 1)) for h, g in curves[n['edge_h']] if h <= n['hours'] + 1] if n and n['needs'].get('Gold Bars') else [], 'haul_common_h': rate['c'],
            'captain_boats': {c: v + 1 for c, v in on.items()}, 'boats': boats, 'at400': len(big), 'total': len(boats), 'levels': lvl_now,
            'big_share_pct': 100 * sum(T[b]['treasurePerHour'] for b in big) / fleet, 'next': n, 'order': out,
            'hauler': hauler + 1, 'next_no': n['boat'] + 1 if n else None, 'hauler_lv': next(b['level'] for b in boats if b['boat'] == hauler), 'hauler_captain': chr(65 + T[hauler]['captainIdx']),
            'finder': finder + 1 if finder is not None else None, 'others': len(boats) - 2, 'finder_captain': chr(65 + s['artifacts']['captain']),
            'artifact_island': isl[best_isl['island']], 'artifact_names': ', '.join(q['name'] for q in best_isl['odds']['artifacts'] if q['rawChance'] > 0),
            'finds_h': F(best_isl), 'fleet_finds_h': sum(F(f) for f in s['fleet']), 'finds_x': F(best_isl) / sum(F(f) for f in s['fleet']),
            'find_every_h': 1 / F(best_isl), 'optimizer_island': isl[s['fleet'][0]['islandIdx']],
            'optimizer_island_find_h': next(F(x) for x in s['artifacts']['by_island'] if x['island'] == s['fleet'][0]['islandIdx']),
            'chest_now': now_t, 'chest_rec': rec_t, 'keep_now_pct': 100 * keep(now_t), 'keep_rec_pct': 100 * keep(rec_t), 'keep_x': keep(rec_t) / keep(now_t),
            'trade': up, 'trade_buys': buys, 'trades': live, 'first_stop': ('The Edge' if n and n['edge_h'] >= 8 else n['islands'][0] if n and n['islands'] else None), 'then_stop': n['islands'][0] if n and n['islands'] else None}


if __name__ == '__main__':
    o = build(); (ROOT / 'model/sailing_review.json').write_text(json.dumps(o, indent=1))
    n = o['next']; print(f"sailing_review: {o['at400']}/{o['total']} at 400, next boat {n['boat'] + 1} (Lv {n['level']}) in ~{n['days']:.0f} days" if n else 'all boats at 400')
