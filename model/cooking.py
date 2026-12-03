"""Cooking planner: plate cap path, which meal to cook, kitchen spice spends, mastery unlocks -> Zemo's Cooking block.

Inputs: data.py (Toolbox parser), review.json.gz (AutoReview Cooking), model/sailing.json (Causticolumn odds).
"""
import gzip, json, re
import spend
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / 'snapshots' / (ROOT / 'snapshots' / 'LATEST').read_text().strip()
# plate-cap sources not yet owned -> (owner, how). Owners from model/jobs.yaml (Spelunking = Autistomatic)
CAP_SRC = {'Grimoire (at most 20)': ('Autiszemo', 'Grimoire upgrade "Supreme Head Chef Status" 0 -> 20 (+1 max plate level each)'),
           'Menagerie': ('Autisticles', 'Menagerie unlock 21: +10 max cooking LV, costs 29.75M Lumi and a higher Menagerie rank'),
           'Lore boss': ('Autistomatic', 'Defeat the Lunarheim cave lore boss in Spelunking: +10')}


# idleon.wiki Table Upgrades: the spice each kitchen's Speed upgrade costs (kitchen 1..10)
SPEED_SPICE = ['Grasslands', 'Encroaching Forest', 'Stinky Sewers', 'Beach Docks', 'Twilight Desert', 'Frosty Peaks',
               'Crystal Caverns', 'Nebulon Mantle', 'Shores of Eternity', 'Smokey Lake']


def _t(s):
    """'1d 11h' / '37m 5s' / '<1s' / '> 999d' -> hours"""
    if '<' in s: return 0.0
    if '>' in s: return 1e9
    h = 0.0
    for v, u in re.findall(r'([\d.]+)\s*([dhms])', s):
        h += float(v) * {'d': 24, 'h': 1, 'm': 1 / 60, 's': 1 / 3600}[u]
    return h


def build():
    # Zack 2026-11-25: Toolbox parser numbers (model/data.py). Meal cap breakdown and next-level times are website-only.
    from data import load
    C = load().system('cooking')
    cap = int(C['mealMaxLevel'])
    meals = []
    for m in C['meals']:
        if not m.get('name') or m['level'] >= cap: continue
        need = (m.get('levelCost') or 0) - (m.get('amount') or 0)
        meals.append({'name': m['name'].replace('_', ' '), 'lv': m['level'], 'bonus': str(m.get('effect', '')).replace('_', ' '), 'next_h': None, 'next': None,
                      'ladles': None, 'short': need if need > 0 else 0,
                      # kitchen work for one level = meals short x cookReq (2026-11-30); walled = next cost far past the 110 cost
                      'work': (need if need > 0 else 0) * (m.get('cookReq') or 1), 'cost': m.get('levelCost') or 0})
    meals.sort(key=lambda x: x['lv'])
    kitchens = []
    for i, k in enumerate(C['kitchens']):
        km = k.get('meal') or {}
        kitchens.append({'k': i + 1, 'meal': str(km.get('name', '')).replace('_', ' '), 'meal_lv': km.get('level'), 'spice': SPEED_SPICE[i] if i < len(SPEED_SPICE) else None, 'rate': None, 'speed': (k.get('speedLv'), None, k.get('speedCost')), 'fire': (k.get('fireLv'), None, k.get('fireCost')),
                         'luck': (k.get('luckLv'), None, k.get('luckCost'))})
    M = C.get('cookingMastery') or {}
    rb = M.get('ribbons') or {}
    div = next((x for x in C['meals'] if x.get('name') == 'Divorce_Cake'), None)
    caust = None
    try:
        so = json.load(open(ROOT / 'model' / 'sailing.json'))
        for r in so['islands']:
            for t, n in zip(r['targets'], r['n_chests']):
                if t.startswith('Causticolumn'): caust = (t.split(' (')[0], n)
    except Exception:
        pass
    lo = min((m['cost'] for m in meals if m['cost']), default=0)
    hi = max((m['cost'] for m in meals if m['cost']), default=0)
    wall = None
    if lo:   # first level whose cost is > 1e20x the level below it = the wall (111 on 2026-11-30)
        by_lv = {}
        for m in C['meals']:
            if m.get('levelCost'): by_lv[m['level']] = m['levelCost']
        for lv in sorted(by_lv):
            if lv - 1 in by_lv and by_lv[lv] > by_lv[lv - 1] * 1e20: wall = lv; break
    for m in meals: m['walled'] = bool(wall and m['lv'] >= wall)
    targets = sorted([m for m in meals if not m['walled'] and m['short'] > 0], key=lambda m: m['work'])[:10]
    have = {}
    for sp in (C.get('spices') or {}).get('available') or []:
        if isinstance(sp, dict) and sp.get('name'): have[sp['name']] = sp.get('amount') or 0
    for k in kitchens:
        k['speed_ok'] = bool(k['spice'] and k['speed'][2] is not None and have.get(k['spice'], 0) >= k['speed'][2])
    out = {'snapshot': SNAP.name, 'cap': cap, 'cap_parts': {}, 'cap_missing': [], 'meals_open': meals, 'kitchens': kitchens,
           'spice_claims': None, 'mastery': {'lv': M.get('level'), 'rate': M.get('expRate'), 'ttl': None},
           'divorce_cake': div and div['level'], 'ribbons': (rb.get('lowest'), rb.get('highest')) if rb else None, 'ribbons_day': None,
           'speed_x1': [], 'causticolumn': caust, 'wall': wall, 'kitchen_targets': [m['name'] + ' ' + str(m['lv']) for m in targets],
           'walled_kitchens': [k['k'] for k in kitchens if wall and (k.get('meal_lv') or 0) >= wall]}
    json.dump(out, open(ROOT / 'model' / 'cooking.json', 'w'), indent=1)
    return out


def card_lines(o):
    L = []
    nxt = o['meals_open']
    low = ', '.join(m['name'] + ' ' + str(m['lv']) for m in nxt[:4])
    if nxt: L.append(f"Lowest meals: {low} (cap {o['cap']}). No Meal Left Behind gives the lowest one +1 Lv each day you play (to 150).")
    if o.get('wall'): L.append(f"Level {o['wall']} is the cost wall: kitchens can't level a meal at {o['wall']}+, only NMLB can.")
    if o.get('walled_kitchens'): L.append(f"Move kitchens {', '.join(map(str, o['walled_kitchens']))} off walled meals: they level nothing there.")
    if o.get('kitchen_targets'): L.append(f"Kitchens on the cheapest next levels: {', '.join(o['kitchen_targets'])}.")
    sp = [k for k in o['kitchens'] if k.get('speed_ok')]
    if sp: L.append(f"Speed affordable now on kitchens {', '.join(str(k['k']) for k in sp)}: spend every spice on Speed, none on Fire or Luck (all recipes unlocked).")
    if o['cap']: L.append(f"Meals cap at level {o['cap']} (180 max).")
    m = o['mastery']
    if m['lv'] is not None: L.append(f"Cooking Mastery is level {m['lv']}. Sweet unlocks when Divorce Cake reaches 75 (it's {o['divorce_cake']}).")
    if o['ribbons']: L.append(f"Ribbons: lowest rank {o['ribbons'][0]}, highest {o['ribbons'][1]}.")
    return L


def routed(o):
    out = {}
    for n in o['cap_missing']:
        w, how = CAP_SRC[n]
        if w.startswith('Autis') and w != 'Autiszemo':
            out.setdefault(w, []).append(f"Cooking plate cap (Zemo): {how}")
    return out


if __name__ == '__main__':
    o = build()
    for l in card_lines(o): print(l, '\n')
