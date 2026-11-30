"""Sailing Lv 400 push (Zack's plan, 2026-11-30).

Rules (from Zack):
- Gold track: every gold bar (SailT0) goes to the first gold boat under 400 (Boat 1, then 2, 3, 4).
  Gold trades win every conflict until all gold boats are 400. After that, skip a trade only if it
  eats the current island's treasure; trades are RNG so any other trade is still taken.
- Island track: all boats sail to the same island, in island order, until the bank covers every
  boat's need of that island's two treasures up to Lv 400, then everyone moves to the next island.
- Levels: buy whatever is affordable, speed first. Planning assumes the lower of loot/speed levels next.
- After every gold boat hits 400, gold banks toward the Lv 600 push.
- Every sailing section starts with the Siege Breaker skilling preset check.

Formulas from IdleonToolbox parsers/world-5/sailing.ts (getBoatUpgradeCostType, getBoatUpgradeCost,
getFutureTrades) and components/.../Chests.jsx (island k chests give SailT(2k+1); two treasures per island).
"""
import gzip, json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ISLANDS = ['Safari Island', 'Beachy Coast', 'Isolated Woods', 'Rocky Peaks', 'Stormy North', 'Snowy South',
           'Toxic Bay Inc', 'Candied Island', 'Fungi Meadows', 'Cloudy Quay', 'Dungeon Cove', 'Crystal Enclave',
           'Petulent Garage', 'Isle of Note', 'The Edge', "World's End", 'The Maw']
TARGET = 400
GOLD_BOATS = [0, 1, 2, 3]  # boat index; loot upgrades cost gold bars
TRADE_HOURS = 6            # getFutureTrades: one trade per 21600 s window
GOLD_ISLAND = 14           # The Edge: T29/T30 pay the most gold per trade (1.6x per island, trades roll T1-T30 only)
# Squads (Claude's call, Zack 2026-11-30 "your judgement, fastest, not 10 boats at once"):
# gold squad = Boats 1-4 farm The Edge so its trade stacks fund the gold boats; island squad = Boats 5-20 on one island.


def cost_type(boat, item):  # item 0 = loot, 1 = speed
    if item == 0:
        return 0 if boat < 4 else min(30, 1 + 2 * (boat - 4))
    return boat if boat < 2 else (1 + 2 * (boat - 2) if boat < 5 else min(30, 2 * (boat - 4)))


def cost(boat, item, lv, disc=1.0):
    t = cost_type(boat, item)
    if t == 0:
        b = (5 + 4 * lv) * (1.17 - 0.12 * lv / (lv + 200)) ** lv
    elif t % 2 == 1:
        b = (5 + 2 * lv) * (1.15 - 0.1 * lv / (lv + 200)) ** lv
    else:
        b = (2 + lv) * (1.12 - 0.07 * lv / (lv + 200)) ** lv
    c = b * disc
    return math.floor(c) if c < 1e6 else c


def island_of(t):  # treasure index -> island index (T0 = gold bars, no island)
    return None if t == 0 else (t - 1) // 2


def fmt(x):
    for u, n in (('T', 1e12), ('B', 1e9), ('M', 1e6), ('K', 1e3)):
        if abs(x) >= n:
            return f"{x / n:.3g}{u}"
    return f"{x:.0f}"


def path_to(boat, loot, speed, target=TARGET):
    """Levels in planning order (lower of loot/speed next, ties -> speed). Yields (item, level)."""
    while loot + speed < target:
        if speed <= loot:
            yield 1, speed; speed += 1
        else:
            yield 0, loot; loot += 1


def need_to_target(boat, loot, speed, target=TARGET):
    need = {}
    for item, lv in path_to(boat, loot, speed, target):
        t = cost_type(boat, item)
        need[t] = need.get(t, 0) + cost(boat, item, lv)
    return need


def buy_now(boat, loot, speed, bank, target=TARGET):
    """Greedy: speed first, then loot, whatever the bank affords. Returns (speed_lvls, loot_lvls, spent)."""
    bank = dict(bank); s = l = 0; spent = {}
    while loot + speed < target:
        bought = False
        for item in (1, 0):
            lv = speed if item else loot
            t = cost_type(boat, item); c = cost(boat, item, lv)
            if bank.get(t, 0) >= c:
                bank[t] -= c; spent[t] = spent.get(t, 0) + c
                if item: speed += 1; s += 1
                else: loot += 1; l += 1
                bought = True; break
        if not bought:
            break
    return s, l, spent


def find_sailing(o):
    if isinstance(o, dict):
        if isinstance(o.get('sailing'), dict) and 'boats' in o['sailing']:
            return o['sailing']
        for v in o.values():
            r = find_sailing(v)
            if r: return r


def load(snap=None):
    snaps = ROOT / 'snapshots'
    if snap is None:
        latest = (snaps / 'LATEST').read_text().strip() if (snaps / 'LATEST').exists() else sorted(
            p.name for p in snaps.iterdir() if p.is_dir())[-1]
        snap = latest
    p = snaps / snap / 'tb_parsed.json.gz'
    return snap, find_sailing(json.load(gzip.open(p)))


def plan(S):
    bank = {int(x['rawName'][5:]): x['amount'] for x in S.get('lootPile', [])}
    boats = sorted(S['boats'], key=lambda b: b['boatIndex'])
    rows = [dict(i=b['boatIndex'], lv=b['lootLevel'] + b['speedLevel'], loot=b['lootLevel'], speed=b['speedLevel'],
                 isl=(b.get('island') or {}).get('name', '?').replace('_', ' '),
                 need=need_to_target(b['boatIndex'], b['lootLevel'], b['speedLevel'])) for b in boats]
    out = {'bank_gold': bank.get(0, 0), 'boats': rows}

    # gold track
    gold_left = [r for r in rows if r['i'] in GOLD_BOATS and r['need'].get(0, 0) > 0]
    if gold_left:
        g = gold_left[0]
        s, l, spent = buy_now(g['i'], g['loot'], g['speed'], {0: bank.get(0, 0), **{k: v for k, v in bank.items() if k}})
        out['gold'] = dict(boat=g['i'] + 1, lv=g['lv'], speed=s, loot=l, need=g['need'].get(0, 0),
                           after=g['need'].get(0, 0) - spent.get(0, 0),
                           other={k: v for k, v in g['need'].items() if k}, queue=[r['i'] + 1 for r in gold_left[1:]])
    else:
        out['gold'] = None  # all gold boats at 400 -> bank toward 600

    # island track: first island (in order) whose two treasures are still short for any boat
    tot = {}
    for r in rows:
        if r['i'] in GOLD_BOATS:
            continue  # gold boats' treasure needs are handled when each one is the gold target
        for t, v in r['need'].items():
            if t: tot[t] = tot.get(t, 0) + v
    cur = None
    for k in range(len(ISLANDS)):
        short = {t: tot.get(t, 0) - bank.get(t, 0) for t in (2 * k + 1, 2 * k + 2) if tot.get(t, 0) > bank.get(t, 0)}
        if short:
            cur = dict(k=k, name=ISLANDS[k], short=short, need={t: tot.get(t, 0) for t in (2 * k + 1, 2 * k + 2)})
            break
    out['island'] = cur
    out['off_island'] = [r['i'] + 1 for r in rows if cur and r['i'] not in GOLD_BOATS and r['isl'] != cur['name']]
    out['off_gold'] = [r['i'] + 1 for r in rows if r['i'] in GOLD_BOATS and r['lv'] < TARGET and r['isl'] != ISLANDS[GOLD_ISLAND]]
    # focus boats = the ones this island feeds (its two treasures), so the card names 2-3 boats, not 20
    out['focus'] = [r['i'] + 1 for r in rows if cur and r['i'] not in GOLD_BOATS and r['lv'] < TARGET
                    and any(cost_type(r['i'], it) in (2 * cur['k'] + 1, 2 * cur['k'] + 2) for it in (0, 1))]

    # who can level right now with what's banked (island treasures; gold reserved for the gold target)
    gb = (out['gold'] or {}).get('boat')
    can = []
    for r in rows:
        if r['lv'] >= TARGET: continue
        b2 = {k: v for k, v in bank.items() if k}  # no gold for non-target boats
        if r['i'] + 1 == gb or r['i'] + 1 not in out['focus']: continue
        s, l, _ = buy_now(r['i'], r['loot'], r['speed'], b2)
        if s or l: can.append((r['i'] + 1, s, l))
    out['can'] = can

    # trades: next 24h (4 windows). Gold wins while gold boats remain; else skip ones eating the island treasure
    tr = []
    for n, t in enumerate(S.get('trades', [])[:4]):
        idx = int(t['rawName'][5:])
        skip = out['gold'] is None and cur and idx in (2 * cur['k'] + 1, 2 * cur['k'] + 2)
        tr.append(dict(when=f"+{n * TRADE_HOURS}h" if n else 'now', t=idx, give=t.get('lootItemCost', 0),
                       gold=t.get('moneyValue', 0), take=not skip, short=bank.get(idx, 0) < t.get('lootItemCost', 0)))
    out['trades'] = tr
    out['done400'] = [r['i'] + 1 for r in rows if r['lv'] >= TARGET]
    return out


def card_lines(S=None):
    if S is None:
        _, S = load()
    p = plan(S)
    L = ["Sailing: switch Siege Breaker to the skilling preset before gathering treasure (sailing talents only count there)."]
    if p['done400']:
        L.append(f"Sailing: boats at Lv 400: {', '.join(map(str, p['done400']))}.")
    if p['off_gold']:
        L.append(f"Sailing gold squad: send Boats {', '.join(map(str, p['off_gold']))} to The Edge. Its treasure pays the most gold per trade, so the stack there funds the gold boats.")
    g = p['gold']
    if g:
        buy = f"buy {g['speed']} speed + {g['loot']} loot levels now" if g['speed'] or g['loot'] else "nothing affordable yet"
        L.append(f"Sailing gold track: Boat {g['boat']} (Lv {g['lv']} -> 400): {buy}. Gold bars {fmt(p['bank_gold'])}; "
                 f"still need {fmt(max(0, g['after']))} gold to 400"
                 + (f" (plus {', '.join(f'{fmt(v)} T{k}' for k, v in g['other'].items())})" if g['other'] else '')
                 + (f". Next gold boats: {', '.join(map(str, g['queue']))}." if g['queue'] else '.'))
    else:
        L.append(f"Sailing gold track: every gold boat is at 400. Bank gold bars for the Lv 600 push ({fmt(p['bank_gold'])} banked).")
    c = p['island']
    if c:
        sh = ', '.join(f"T{t} {fmt(v)} short" for t, v in c['short'].items())
        L.append(f"Sailing island squad (Boats 5-20): all to {c['name']} (island {c['k'] + 1}) until its treasures cover Lv 400 for "
                 f"Boats {', '.join(map(str, p['focus']))} ({sh}). Then everyone moves to the next island."
                 + (f" Move Boats {', '.join(map(str, p['off_island']))} there." if p['off_island'] else " All there."))
    else:
        L.append("Sailing island track: every island treasure needed for Lv 400 is banked. Level the boats.")
    if p['can']:
        L.append("Sailing level now (speed first): " + '; '.join(f"Boat {b} +{s} speed +{l} loot" for b, s, l in p['can']) + '.')
    if p['trades']:
        L.append("Sailing trades next 24h (one per 6h): " + '; '.join(
            f"{t['when']} T{t['t']} {fmt(t['give'])} -> {fmt(t['gold'])} gold {'TAKE' if t['take'] else 'SKIP (island treasure)'}"
            + (" (you hold less than it asks; take it if the game lets you)" if t['short'] and t['take'] else '')
            for t in p['trades']) + '.')
    return L


if __name__ == '__main__':
    snap, S = load(sys.argv[1] if len(sys.argv) > 1 else None)
    print(f"save {snap}")
    p = plan(S)
    for r in p['boats']:
        print(f"Boat {r['i'] + 1:2} Lv {r['lv']} ({r['loot']}/{r['speed']}) {r['isl']:15} need to 400: "
              + ', '.join(f"T{k} {fmt(v)}" for k, v in sorted(r['need'].items())))
    print()
    print('\n'.join(card_lines(S)))
