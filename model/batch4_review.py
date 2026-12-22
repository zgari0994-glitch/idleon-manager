"""Cooking, Meals (ribbons), Research, Breeding, Death Note, Farming, Gaming, Cogs, Lab (T276 batch 4, Claude's review).
Toolbox parser on the save + the optimizer results, no guesses. Optimizer results over 36h older than the save raise, so raw lines come back."""
import gzip, json, math, sys
from pathlib import Path
from data import load
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path: sys.path.append(str(ROOT))      # territory.py is imported as model.territory
nice = lambda s: str(s).replace('_', ' ')
num = lambda x: float(x or 0)
short = lambda n: next((f'{n / d:.3g}{s}' for d, s in ((1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')) if n >= d), f'{n:.0f}')


def res(D, f):
    J = json.load(open(ROOT / 'results' / 'corgan' / f'{f}.json'))
    import datetime
    t = lambda x: datetime.datetime.strptime(x, '%Y%m%dT%H%M')
    if t(D.stamp) - t(J['snapshot']) > datetime.timedelta(hours=36): raise ValueError(f"{f} results are from save {J['snapshot']}")      # optimizers run once a day (PLAN 5.7), so a same-day second pull still counts
    return J


def raws():
    """Every kept save, oldest first: (stamp, hours, field reader). Used only for measured rates."""
    import datetime
    for d in sorted((ROOT / 'snapshots').glob('2*')):
        if not (d / 'raw.json.gz').exists(): continue
        r = json.load(gzip.open(d / 'raw.json.gz')); r = r.get('data', r)
        h = datetime.datetime.strptime(d.name, '%Y%m%dT%H%M').timestamp() / 3600
        yield d.name, h, (lambda k, r=r: json.loads(r[k]) if isinstance(r.get(k), str) else r.get(k))


def cooking():
    """Mastery EXP first (Pulse: rank 15). The free point goes where corgan's rate is best; the full split is his optimum."""
    D = load(); m = res(D, 'cooking')['mastery']; o = m['optimal']; cur = m['currentRate']; left = m['expToNext']
    r = max((x for x in m['ranking'] if not x['locked']), key=lambda x: x['newRate']); nm = lambda s: s.split(' ')[0].title()
    mv = [x for x in o['levels'] if x['optimal'] != x['current']]; big = o['rate'] >= 1.05 * r['newRate']
    peach = next(x for x in D.get('account.cooking.meals') if x['name'] == 'Yumi_Peachring')['cookingMasteryNode']['level']
    C = {c['name']: c['points'] for c in D.get('account.cooking.cookingMastery')['categories']}
    if any(C.get(x['name'].split(' ')[0]) != x['curLv'] for x in m['ranking']): return {'open': True, 'peach': peach, 'peach_on': peach < 15 or None}      # points moved since the optimizer ran
    return {'open': m['masteryLevel'] < 15, 'rank': m['masteryLevel'], 'pt': bool(m['pointsAvailable']) or None, 'to': nm(r['name']), 'cur': cur, 'new': r['newRate'], 'h0': left / cur, 'h1': left / r['newRate'],
            'full': (', '.join(f"{nm(x['upgrade'])} {x['optimal']}" for x in mv) if big and mv else None), 'best': o['rate'], 'h2': left / o['rate'], 'peach': peach, 'peach_on': peach < 15 or None}


def meals():
    """Ribbon shelf as rank-1 units (two of a rank make the next). Days to the next Peachring rank = units short / units gained a day since the last one-off jump."""
    D = load(); S = [(h, [int(x) for x in g('Ribbon')]) for s, h, g in raws() if s <= D.stamp]; now = S[-1][1]; tot = lambda R: sum(2 ** x for x in R[:28] if x)
    pr = now[28 + 64]; need = 2 ** pr - tot(now); names = [m['name'] for m in D.get('account.cooking.meals')]
    gains = [((tot(b) - tot(a)), hb - ha) for (ha, a), (hb, b) in zip(S, S[1:]) if a[28:] == b[28:] and 0 <= tot(b) - tot(a) < 2 ** 14]      # a jump of 2^14+ is a one-off, not daily income
    day = 24 * sum(g for g, _ in gains) / sum(h for _, h in gains) if gains else 0
    wm = names.index('Woahtermelon'); w = now[28 + wm]; use = max((x for x in now[:28] if w < x <= 13), default=None)      # 13 at most: a small slice of the Peachring stack
    return {'open': pr < 25, 'peach': pr, 'next': pr + 1, 'ready': need <= 0 or None, 'far': (need > 0 and day > 0) or None, 'days': need / day if day else None, 'wm': w, 'use': use if need > 0 and w < 13 else None,
            'delay': 2 ** use / day if use and day else None}


def research():
    """corgan's 24h layout (tournament off) when it clears the 5% bar, the daily rolls, and where the next grid point goes."""
    D = load(); J = res(D, 'research'); a = D.get('account.research'); g = a['gridSquares'][210]; n = len(J['shape_moves']) + len(J['lens_moves'])
    if g['name'] != 'Oresome_Munchers': raise ValueError('grid square moved')
    up = next((e['hour'] for e in J['later_events'] if e['event'] == 'level-up'), None); pts = int(num(a['gridPTSavailable']))
    return {'open': True, 'n': n if n and J['gain_pct'] >= 5 else None, 'gain': J['gain_pct'], 'lv1': J['research_level'] + 1, 'up': up and f'{up:.0f}', 'rolls': a['dailyRollsLeft'] or None, 'found': a['totalOccurrencesFound'], 'left': sum(1 for o in a['observations'] if not o.get('found')),
            'pt_now': (pts and g['level'] < g['maxLv']) or None, 'pt_next': (not pts and g['level'] < g['maxLv']) or None}


def goal(L): return math.floor((1 + L ** 1.6) * 1.7 ** L)      # Toolbox getLevelGoal: shiny EXP needed to be past level L


def breeding():
    """Shiny fence: what's on it, whether it's capped, the measured EXP a pet makes a day, then the order: faster shinies, meal shinies, the rest, all to 14 (Will309)."""
    import brain_spec
    D = load(); b = D.get('account.breeding'); P = [p for w in b['pets'] for p in w]; by = {p['monsterRawName']: p for p in P}; cap = b['maxShinyLevel']
    F = {k: v['shiny'] for k, v in b['fencePetsObject'].items() if v.get('shiny')}; stuck = [(by[k], n) for k, n in F.items() if k in by and by[k]['shinyLevel'] >= cap]; n = sum(F.values())
    per = None; H = [(h, g) for s, h, g in raws() if s <= D.stamp]
    ix = {p['monsterRawName']: (w, i) for w, l in enumerate(b['pets']) for i, p in enumerate(l)}
    if len(H) > 1 and F:
        k = max(F, key=F.get); w, i = ix[k]; (h0, g0), (h1, g1) = H[-2], H[-1]
        same = lambda g: sum(1 for p in g('Pets')[:len(b['rawFencePets'])] if p[0] == k and int(p[1]) == 5)
        if same(g0) == same(g1) == F[k]: per = 24 * (num(g1('Breeding')[22 + w][i]) - num(g0('Breeding')[22 + w][i])) / (h1 - h0) / F[k] or None
    to = 14; todo = [p for p in P if p['shinyLevel'] < to]; left = lambda p: goal(to - 1) - p['shinyProgress'] + 1
    kind = lambda p: 0 if 'Faster_Shiny' in p['rawPassive'] else 1 if 'All_Meals' in p['rawPassive'] else 2
    todo.sort(key=lambda p: (kind(p), left(p))); fast = [p for p in todo if kind(p) == 0]; meal = [p for p in todo if kind(p) == 1]; eggs = sum(1 for e in b['eggs'] if e)
    done = [(by[k], m) for k, m in F.items() if k in by and by[k]['shinyLevel'] >= to]
    days = lambda ps, m: sum(left(p) for p in ps) / per / m if per and ps else None
    sw = []
    brain_spec._territory_swaps(lambda who, sy, text, why, *a, **k: sw.append((text, why)))
    U = [u for u in b['petUpgrades'] if u['name'] == 'Grand_Martial_of_Shinytown'][0]; c = U['baseMatCost'] * (1 + U['level']) * U['costMatScale'] ** U['level']; dna = num(b['deadCells'])
    ok = bool(todo) and bool(stuck)
    return {'open': bool(todo), 'stuck': ok or None, 'move': (bool(done and todo) and not ok) or None, 'done': ' and '.join(nice(p['monsterName']) for p, _ in done), 'n': n, 'pet': ' and '.join(nice(p['monsterName']) for p, _ in stuck), 'stuck_n': sum(m for _, m in stuck), 'cap': cap, 'eggs': eggs, 'per': per and short(per), 'first': todo and nice(todo[0]['monsterName']),
            'fast': ', '.join(nice(p['monsterName']) for p in fast), 'fast_d': days(fast, n), 'meal': ' and '.join(nice(p['monsterName']) for p in meal), 'meal_d': days(meal, n), 'timed': (per and fast and meal and True) or None,
            'order': ', then '.join(filter(None, [', '.join(nice(p['monsterName']) for p in fast), ' and '.join(nice(p['monsterName']) for p in meal)])) if not (per and fast and meal) and (fast or meal) else None, 'under': len(todo), 'all_d': days(todo, n), 'swap': sw[0][1] if sw else None, 'swap_t': sw[0][0].split(': ', 1)[-1] if sw else None,
            'dna': dna >= c or None, 'dna_lv': f"{U['level']} -> {U['level'] + 1}", 'dna_c': c, 'dna_have': dna}


def death_note():
    """Quickest W7 Eclipse Zemo can finish on one short claim (corgan's kill credit), and Glunko on Topher (Will309 100K, Pulse 1M)."""
    D = load(); d = res(D, 'deathnote'); afk = json.load(open(ROOT / 'results' / 'corgan' / 'afk.json')); best = []
    for w in d['worlds']:
        for r in w['rows']:
            if r['eclipsed']: continue
            for c in afk['characters']:
                if c['name'] != 'Autiszemo': continue
                for m in c['maps']:
                    if m['mapIdx'] == r['map_idx'] and m.get('kill_credit') and (m.get('survivability') or 0) >= 100 and not m.get('partial'): best.append((r['kills_to_eclipse'] / (m['kill_credit'] / m['claim_hours']), r['name'], m['map'], m['world']))
    best.sort(); q = best[0] if best and best[0][0] <= 4 else None; gl = next(x for x in d['minibosses'] if x['raw'] == 'slimeB')
    P = json.load(open(ROOT / 'results' / 'corgan' / 'pickle.json'))['pickles_in_storage']
    return {'open': True, 'mob': q and q[1], 'map': q and f'W{q[3]} {q[2]}', 'h': q and max(1, math.ceil(q[0])), 'then': ', '.join(f'{b[1]} ({b[0]:.0f}h)' for b in best[1:4]) or 'none', 'done': d['totals']['eclipsed'], 'mobs': d['totals']['mobs'],
            'gl': gl['kills'] < 100000 or None, 'gk': gl['kills'], 'pickles': P}


def farming():
    """Land rank points = corgan's rank XP plan. Also prices the bean trade (needs Zack's OK, so it is never a card line)."""
    D = load(); J = res(D, 'farming'); p = J['land_rank']['plan']; f = D.get('account.farming'); M = {m['name']: m for m in f['market']}
    ev = J['evolution']['chain']; bt = J['beans']; e = M['EVOLUTION_GMO']; beans = num(bt['beansAfterTrade']); c = num(e['cost']); k = 0
    while beans >= c: beans -= c; c *= e['costExponent']; k += 1
    stocked = J['overview']['diagnostics']['gmoCounts'][0]; gain = stocked * (math.log10(1 + (e['level'] + k) * .008) - math.log10(1 + e['level'] * .008))      # Toolbox: (1 + level x 0.8%) ^ crops with 200+
    seed = max((x['seed'] for x in f['plot'] if x['seedType'] == 6), key=lambda s: s['seedId'], default=None); step = -math.log10(seed['nextCropDecay']) if seed else None; ch = ev['steps'][0]['chance'] if ev.get('steps') else 1
    return {'open': True, 'pts': p['pointsAvailable'] if f['availablePoints'] == p['pointsAvailable'] and p['pointsAvailable'] else None, 'buys': ', '.join(f"{x['name']} +{x['delta']}" for x in p['changes']), 'gain': 100 * num(p['relativeGain']), 'found': f['cropsFound'], 'crop_days': num(ev['expectedSeconds']) / 86400,
            'trade_beans': short(num(bt['beansAfterTrade'])), 'trade_x': num(bt['beansAfterTrade']) / num(bt['previousBest']), 'trade_ev': f"{e['level']} -> {e['level'] + k}", 'trade_gain_log10': gain, 'trade_new_crops': math.floor((gain + math.log10(ch)) / step) + 1 if step and gain else None, 'stocked': stocked}


def gaming():
    """Palette seats: colors past Pulse's cap come out, his picks go in. Black Stars can't be refunded, so they're only named when one is free."""
    D = load(); g = D.get('account.gaming'); P = {x['name']: x for x in g['palette'] if isinstance(x, dict)}; on = [n for n, x in P.items() if x.get('active')]
    over = [n for n in ('Light_Cyan', 'Creamy_Orange') if n in on and P[n]['bonus'] >= 100]; want = [n for n in ('Honey_Yellow', 'Violet', 'Peachy_Pink', 'Orange_Red') if n not in on]
    out = over + [n for n in on if n not in over and n not in ('Honey_Yellow', 'Violet', 'Peachy_Pink', 'Orange_Red')]; k = min(2, len(want), len(out)) if over else 0
    odds = lambda n: f"1 in {1 / P[n]['chance']:,.0f} plants"
    nx = min((s for s in g['superbitsUpgrades'] if not s.get('unlocked')), key=lambda s: s['cost'], default=None); used = sum(x.get('blackStars') or 0 for x in P.values()); have = next(b['value'] for b in D.get('account.menagerie')['boosts'] if 'Black_Stars' in b['description'] or 'Black Stars' in b['description'])
    return {'open': True, 'swap': bool(k) or None, 'out': ' and '.join(map(nice, out[:k])), 'in': ' and '.join(map(nice, want[:k])), 'over': over and nice(over[0]), 'over_pct': over and P[over[0]]['bonus'], 'odds': '; '.join(f'{nice(n)} {odds(n)}' for n in want[:k]),
            'star': max(0, int(num(have)) - used) or None, 'buy': (nx and nx['cost'] <= g['bits']) and nice(nx['name']) or None, 'superbit': nx and nice(nx['name']), 'superbit_x': nx and nx['cost'] / g['bits']}


def cogs():
    """corgan's construction EXP board, his priority (EXP over build), past the 5% bar."""
    D = load(); r = res(D, 'cogs')['goals']['conexp']; n = len(r['moves']) + len(r['tiny_moves']); c = r['change_pct']
    return {'open': True, 'n': n if c['conexp'] >= 5 else None, 'exp': c['conexp'], 'build': abs(c['build'])}


def lab():
    """The two missing jewels: which material is still short, with the days left at the spice rate measured between saves."""
    D = load(); L = D.get('account.lab'); S = {s['rawName']: s for s in D.get('account.cooking.spices')['available']}; M = D.get('account.cooking.meals'); out = []
    for j in L['jewels']:
        if j.get('acquired'): continue
        for r in j['requirements']:
            raw = r['rawName']; a = r['amount']
            if raw.startswith('CookingSpice'): have = num(S[raw]['amount'])
            elif raw.startswith('CookingM'): have = num(M[int(raw[8:])]['amount'])
            else: have = num(D.item_count(raw))
            if have < a: out.append((nice(j['name']), nice(r['name']), a - have, a, raw.startswith('CookingSpice')))
    only = out and all(o[4] for o in out)
    return {'open': any(not j.get('acquired') for j in L['jewels']), 'spice': bool(only) or None, 'list': '; '.join(f'{j} needs {short(n)} more {m} spice' for j, m, n, a, _ in out), 'on': sum(1 for x in L['labBonuses'] if x.get('active')), 'all': len(L['labBonuses'])}


if __name__ == '__main__':
    for f in (cooking, meals, research, breeding, death_note, farming, gaming, cogs, lab): print(f.__name__, json.dumps(f(), indent=0))
