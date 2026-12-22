"""Trap reset (A: Zack 2026-12-22 "full reset of trapping"): every trap works toward a critter vial at 13, on 10-hour Royal boxes, whole characters at a time.
Yields = corgan trapping.js by_critter (results/corgan/traps.json). Vial costs = trapplan.VIAL_COST. Box length is my read: no 40h waits, and the W3 drone collects once a day anyway.
A setup already running that still covers every open vial is kept, so the card doesn't reshuffle for nothing."""
import itertools, math
from trapplan import VIAL_COST, VIAL_MAX
from muncher_review import NICK
BOX = 10; NAMES = {'Critter1': 'Froge', 'Critter2': 'Crabbo', 'Critter3': 'Scorpie', 'Critter4': 'Mousey', 'Critter5': 'Owlio', 'Critter6': 'Pingy', 'Critter7': 'Bunny', 'Critter8': 'Dung Beat', 'Critter9': 'Honker', 'Critter10': 'Blobfish', 'Critter11': 'Tuttle'}


def build(D, chars):
    st = {x['rawName']: float(x['amount'] or 0) for x in D.get('account.storage.list')}
    v = D.get('account.alchemy.vials'); need, vial = {}, {}
    for x in (v.values() if isinstance(v, dict) else v):
        k, lv = str(x.get('mainItem') or ''), x.get('level') or 0
        if k in NAMES and 0 < lv < VIAL_MAX:
            left = sum(VIAL_COST[lv:VIAL_MAX]) - st.get(k, 0)
            if left > 0: need[k] = left; vial[k] = (x['name'].replace('_', ' ').title(), lv)
    if not need: return {'need': {}, 'done': True}
    who = [NICK[c['name']] for c in chars]
    per = {NICK[c['name']]: {k: 8 * next(r[2] * r[0] for r in rows if abs(r[0] - BOX) < .02 and r[1] == 6) for k, rows in c['by_critter'].items()} for c in chars}
    live = D.get('account.traps'); now = {NICK[c['name']]: {(t['rawName'], t['trapData']['trapTime']) for t in live[c['ci']]} for c in chars}
    cur = {n: next(iter(s))[0] if len(s) == 1 and next(iter(s))[1] == BOX * 3600 else None for n, s in now.items()}
    ks = sorted(need, key=lambda k: -need[k] / per[who[0]][k])
    rounds = lambda a: max(math.ceil(need[k] / max(1, sum(per[n][k] for n in a if a[n] == k))) for k in ks)
    spare = min(who, key=lambda n: per[n][ks[0]])      # weakest trapper: green stacks
    gs = [x['rawName'] for x in D.get('account.looty.slabItems') if x['rawName'] in NAMES and not x.get('greenStacked') and x['rawName'] not in need and st.get(x['rawName'], 0) < 1e7]
    if set(ks) <= set(cur.values()) and all(cur[n] in need for n in who if n != spare): return {'need': need, 'vial': vial, 'keep': True, 'rounds': rounds(cur), 'set': cur, 'spare': spare, 'gs': gs}
    team = [n for n in who if n != spare]; best = None
    for a in itertools.product(ks, repeat=len(team)):
        m = dict(zip(team, a)); got = {k: 0 for k in ks}
        for n, k in m.items(): got[k] += per[n][k]
        if not all(got.values()): continue
        r = max(need[k] / got[k] for k in ks); s = (math.ceil(r), sum(cur[n] != k for n, k in m.items()), r)
        if best is None or s < best[0]: best = (s, m)
    return {'need': need, 'vial': vial, 'keep': False, 'rounds': best[0][0], 'set': best[1], 'spare': spare, 'gs': gs, 'per': per}


def card(D, chars):
    x = build(D, chars)
    if x.get('done'): return {'reset': None, 'running': None}
    by = {}
    for n, k in x['set'].items():
        if k in x['need']: by.setdefault(k, []).append(n)
    lst = '. '.join(f"{NAMES[k]}: {', '.join(by[k])} ({x['vial'][k][0]} {x['vial'][k][1]} to 13)" for k in by)
    gs = [NAMES[k] for k in x['gs']]
    if gs and not x['keep']: lst += f". {x['spare']}: 8 traps split over {' and '.join(gs)} (green stacks)"
    return {'reset': (not x['keep']) or None, 'running': x['keep'] or None, 'setup': lst, 'rounds': x['rounds'], 'fast': f"{x['rounds'] / 2:g}", 'nv': len(x['need'])}
