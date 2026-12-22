"""Sneaking, God Rank (Divinity), Greenstacks, Tesseract (T273 batch 2, Claude's review). Toolbox parser on the save, no guesses."""
import json
import math
from pathlib import Path
from data import load
ROOT = Path(__file__).resolve().parent.parent
nice = lambda s: s.replace('_', ' ')
num = lambda x: float(x or 0)


def short(x):
    for d, s in ((1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if x >= d: return f'{x / d:.3g}{s}'
    return f'{x:.0f}'


def door_rate(D, floor):
    """Door damage per hour, measured: this save against the newest older save on the same mastery with the same door open. None = can't measure."""
    now = D.get('account.sneaking')
    for p in sorted((x for x in (ROOT / 'snapshots').iterdir() if x.is_dir() and x.name < D.stamp), reverse=True):
        try: O = load(p.name)
        except Exception: continue
        o = O.get('account.sneaking')
        if o['selectedNinjaMastery'] != now['selectedNinjaMastery']: return None
        hrs = (D.save_time - O.save_time) / 3600; hit = num(now['doorsCurrentHp'][floor]) - num(o['doorsCurrentHp'][floor])
        if hrs >= 6: return hit / hrs if hit > 0 else None
    return None


def sneaking():
    """Ninja Knowledge walk with the jade in the bank. Costs = Toolbox getJadeUpgCost at the current level (_zack.web.ninjaUpgradeCosts), next levels by the same formula.
    Way of Bargain first, while a level saves more on the rest of the jade than it costs; then door damage, best gain per jade."""
    D = load(); s = D.get('account.sneaking'); jade = left = num(s['jadeCoins'])
    U = {u['name']: u for u in s['upgrades']}; C = {c['name']: c['cost'] for c in D.raw['account']['_zack']['web']['ninjaUpgradeCosts']}
    if any(isinstance(C[n], dict) for n in ('Way_of_Bargain', 'True_Battering', 'Mahjong_Boosters', 'Way_of_Haste')): raise ValueError('Toolbox could not price Ninja Knowledge')
    b, b0 = U['Way_of_Bargain'], U['Way_of_Bargain']['level']; lv = b0
    grow = 1 + (num(b['x8']) - 1) / (1 + U['Cheaper_Bargain']['value'] / 1500)
    price = lambda L: C['Way_of_Bargain'] * grow ** (L - b0) * (100 + b0) / (100 + L)
    while b['isUnlocked'] and price(lv) < left / (101 + lv): left -= price(lv); lv += 1
    cut = (100 + lv) / (100 + b0)
    door = {'True_Battering': num(U['True_Battering']['value']), 'Mahjong_Boosters': num(U['Mahjong_Boosters']['value']), 'Way_of_Haste': num(U['Way_of_Haste']['value'])}
    at = {n: U[n]['level'] for n in door}; base = dict(door); cost = {n: C[n] / cut for n in door}
    while True:
        ok = [n for n in door if cost[n] <= left]
        if not ok: break
        n = max(ok, key=lambda n: math.log1p(num(U[n]['modifier']) / (100 + door[n])) / cost[n])
        left -= cost[n]; at[n] += 1; door[n] += num(U[n]['modifier']); cost[n] *= num(U[n]['x8'])
    x = math.prod((100 + door[n]) / (100 + base[n]) for n in door)
    f = next((i for i, (h, m) in enumerate(zip(s['doorsCurrentHp'], s['doorMaxHps'])) if num(h) < num(m)), None)
    rate = door_rate(D, f) if f is not None else None
    eta = (num(s['doorMaxHps'][f]) - num(s['doorsCurrentHp'][f])) / rate if rate else None
    after = num(s['doorMaxHps'][f + 1]) / rate if rate and f + 1 < len(s['doorMaxHps']) else None
    chuck = [i for i, p in enumerate(s['players']) if 'Nunchaku' in p['equipment'][1]['name'] and p['floor'] > 0]
    looters = [i for i, p in enumerate(s['players']) if 'love' in p['equipment'][1]['name'] and p['floor'] > 0]
    scroll = next((i for i in chuck if any(e['name'] == 'Scroll_of_Power' for e in s['players'][i]['equipment'])), None)
    gl = [e for e in s['inventory'] if e['name'] == 'Thundergloves']
    from score import NICK
    return {'open': s['ninjaMastery'] < 8, 'mastery': s['ninjaMastery'], 'bargain': f"{b0} -> {lv}" if lv > b0 else None, 'cut': cut,
            'door_buys': ', '.join(f"{nice(n)} {U[n]['level']} -> {at[n]}" for n in sorted(at, key=lambda n: base[n] - door[n]) if at[n] > U[n]['level']) or None,
            'door_x': (x - 1) * 100, 'door': None if f is None else f + 1, 'pct': None if f is None else 100 * num(s['doorsCurrentHp'][f]) / num(s['doorMaxHps'][f]),
            'eta': eta, 'next_days': after / 24 if after else None, 'next_days_after': after / 24 / x if after else None, 'jade': jade,
            'swap': NICK[D.characters[scroll]['name']] if scroll is not None and gl and not looters else None, 'breakers': len(chuck) - 1,
            'rolls': s['remainingPristineRolls'], 'missing': sum(1 for p in s['pristineCharms'] if not p['unlocked'])}


def divinity():
    """One God Rank by a sure offering, then transmute the rest. Costs = Toolbox getDivinityOfferings on this save; points per hour = corgan's parked rate (never checked in game)."""
    from score import NICK
    D = load(); v = D.get('account.divinity'); rank = v['godRank']; pts = num(v['divinityPoints']); n = v['unlockedDeities']
    sure = min((num(o['cost']) / o['chance'] for o in v['offerings']))
    base = lambda k: 20 * (k + 1.3) ** 2.3 * 2.2 ** k + 60
    af = (sure / base(n)) ** (1 / (n - 2)); nxt = base(n + 1) * af ** (n - 1)
    J = json.load(open(ROOT / 'results' / 'corgan' / 'coralkid.json'))
    if J.get('snapshot') != D.stamp: raise ValueError(f"Coral Kid results are from save {J.get('snapshot')}")
    best = max(J['parked_rates'], key=lambda c: c['points_hr'] or 0); hr = best['points_hr'] or 0
    want = sure / .9; hours = max(0, want - pts) / hr if hr else None      # Pulse: spend about 90%, transmute the rest
    short_trip = hours is not None and hours <= 3
    return {'open': rank < 12, 'rank': rank, 'next': rank + 1, 'after_rank': rank + 2, 'pts': short(pts), 'sure': short(sure), 'want': short(want), 'who': NICK[best['name']], 'hours': hours, 'mins': 5 * math.ceil((hours or 0) * 12),
            'trip': (short_trip and pts < want) or None, 'pay': (pts >= want) or None, 'after': short(nxt), 'after_h': nxt / hr if hr else None, 'rate': short(hr)}


def greenstacks():
    """Items a town shop can finish as a stack, from today's stock (Toolbox shopStock) and what is in storage."""
    D = load(); own = {}
    for x in D.get('account.storage.list'): own[x.get('rawName')] = own.get(x.get('rawName'), 0) + num(x.get('amount'))
    todo = {x['rawName']: nice(x['name']) for x in D.get('account.looty.slabItems') if x.get('greenstackable') and not x.get('greenStacked')}
    sellers = {}
    for shop in D.get('account.shopStock'):
        for it in shop or []:
            if it['rawName'] in todo:
                r = sellers.setdefault(it['rawName'], [0, nice(it['shopName'])]); r[0] += num(it['amount'])
    rows = [(math.ceil((1e7 - own.get(k, 0)) / a), todo[k], shop, a) for k, (a, shop) in sellers.items() if a > 0 and own.get(k, 0) < 1e7]
    now = sorted(r for r in rows if r[0] <= 1); soon = sorted(r for r in rows if 1 < r[0] <= 14)
    n = D.get('account.looty.greenStackedCount')
    return {'open': n < 400, 'n': n, 'now': ' and '.join(r[1] for r in now) or None, 'now_n': len(now), 'now_shop': ' and '.join(dict.fromkeys(r[2] for r in now)),
            'soon': ', '.join(f"{r[1]} ({r[0]} days)" for r in soon) or None, 'soon_shop': ' and '.join(dict.fromkeys(r[2] for r in soon)), 'soon_n': len(soon), 'after': n + len(now) + len(soon)}


def tesseract():
    """Cheapest levels to the next unlock, levels in that unlock, then the optimizer's own order with what is left. Costs = Toolbox getUpgradeCost, same formula for later levels."""
    D = load(); t = D.get('account.tesseract'); T = ['Purple', 'Brown', 'Green', 'Red', 'Silver', 'Gold']; bal = {x['name']: num(x['value']) for x in t['tachyons']}
    U = {u['name']: dict(u, col=T[int(u['x3'])], lv=u['level']) for u in t['upgrades'] if u['name'] != 'Boundless_Energy'}
    from batch3_review import KEEP, held, hoards, pool
    H = {T[i]: u for i, u in hoards(t['upgrades'], T).items()}; floor = {c: KEEP * v if c in H else 0 for c, v in bal.items()}
    x = pool(D)[2]      # T274: the save shows the discounted price, but the day's discounted buys go to the armory first
    c0 = lambda u, L: L + (u['x1'] + L) * (u['x2'] + .01) ** L
    cost = lambda u: num(u['cost']) * x * c0(u, u['lv']) / c0(u, u['level'])
    left, tot = dict(bal), t['totalUpgradeLevels']; start = tot
    def buy(u):
        nonlocal tot
        if u['lv'] >= u['x4'] or tot < (u['x6'] or 0) or cost(u) > left[u['col']] - floor[u['col']]: return False
        left[u['col']] -= cost(u); u['lv'] += 1; tot += 1; return True
    goal = min((u for u in U.values() if not u['unlocked']), key=lambda u: u['x6']); picks = {}
    while tot < goal['x6']:
        ok = [u for u in U.values() if u['unlocked'] and u['lv'] < u['x4'] and cost(u) <= left[u['col']] - floor[u['col']]]
        if not ok: break
        u = min(ok, key=lambda u: cost(u) / bal[u['col']]); buy(u)
    cheap = [f"{nice(u['name'])} {u['level']} -> {u['lv']}" for u in sorted(U.values(), key=lambda u: u['level'] - u['lv']) if u['lv'] > u['level']]
    reached = tot >= goal['x6']; spent = max(1 - left[c] / bal[c] for c in bal if bal[c]); mid = {k: u['lv'] for k, u in U.items()}
    if reached:
        while buy(goal): pass
    for r in D.raw['account']['_zack']['plans']['tesseract']['rows']:
        while U[r['name']]['lv'] < r['to'] and buy(U[r['name']]): pass
    rest = [f"{nice(k)} to {u['lv']}" for k, u in U.items() if u['lv'] > mid[k] and u is not goal]
    return {'open': start < 3700, 'total': start, 'n': len(cheap) and sum(mid[k] - u['level'] for k, u in U.items()) or None, 'cheap': ', '.join(cheap), 'reached': (reached and bool(cheap)) or None, 'unlock': nice(goal['name']), 'unlock_at': goal['x6'],
            'spent': spent * 100, 'goal_lv': goal['lv'], 'rest': ', '.join(rest) or None, 'end': tot, 'gap': 3700 - tot, 'last': (reached and not rest) or None, **held({T.index(c): u for c, u in H.items()}, T, [bal[c] for c in bal], [left[c] for c in bal], lambda n: U[n]['lv'])}


if __name__ == '__main__':
    for f in (sneaking, divinity, greenstacks, tesseract): print(f.__name__, f())
