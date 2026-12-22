"""Royal Armory, Spelunking, Compass, Grimoire, Worship (T274 batch 3, Claude's review). Toolbox parser on the save, no guesses.
Masterclass prices: Daily Shopping Spree makes the first N masterclass buys a day 80% cheaper, ONE pool for armory + Grimoire + Compass + Tesseract
(game option 480 counts them). While any are left the save shows the discounted price, so every later level really costs 5x that."""
import json, re
import math
from pathlib import Path
from data import load
ROOT = Path(__file__).resolve().parent.parent
nice = lambda s: s.replace('_', ' ')
num = lambda x: float(x or 0)


def pool(D):
    """(discounted buys a day, left today, what to multiply a price in the save by to get the full price)."""
    t = next(t for t in D.get('account.legendTalents')['talents'] if t['name'] == 'Daily_Shopping_Spree')
    day = int(num(t['bonus'])); left = max(0, day - int(num(D.get('account.accountOptions')[480])))
    return day, left, 5 if left else 1


def ups(rows): return ', '.join(f'{nice(n)} {a} -> {b}' for n, a, b in rows) or None


KEEP = .1      # T277: share of a pile that stays when a Hoarding upgrade pays per power of 10 of it. Spending 90% costs one power of ten, the next 9% costs another, so the last tenth is the dearest part to spend (my read)


def hoards(ups_, names):
    """{currency index: its Hoarding upgrade} for the ones he has levels in (+x% of a stat per power of 10 owned)."""
    out = {}
    for u in ups_:
        if 'Hoarding' in u['name'] and 'per_POW_10' in u['description'] and u['level']:
            i = next((i for i, n in enumerate(names) if re.search(rf'POW_10_{n}', u['description'])), None)
            if i is None: raise ValueError(f"hoarding upgrade {u['name']}: currency not found")
            out[i] = u
    return out


def held(H, names, have, bal, lv):
    """What's kept, and what each Hoarding bonus goes from and to after the buys (its own new levels counted)."""
    used = [i for i in H if bal[i] < have[i] * .999]; rows = []
    for i in used:
        u = H[i]; per = num(u['bonus']) / u['level']; a = u['level'] * per * math.log10(have[i]); b = lv(u['name']) * per * math.log10(max(bal[i], 1))
        rows.append((nice(re.sub(r'^\+[\d.,]+%_|_per_POW.*', '', u['description'])), a, b))
    big = lambda n: next(f'{n / d:.3g}{s}' for d, s in ((1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K'), (1, '')) if n >= d)
    return {'keep': ', '.join(f'{big(KEEP * have[i])} {names[i]}' for i in H) or None, 'drops': ', '.join(f'{n} +{a:,.0f}% to +{b:,.0f}%' for n, a, b in rows) or 'none of them move'}


def armory():
    """Cheapest shelf level first (Pulse), each priced as a share of the resource it uses. Price = Toolbox getArmoryUpgradeCost, scaled to later levels."""
    D = load(); day, left, x = pool(D); a = D.get('account.royalGuardian.armory'); st = [num(v) for v in D.get('account.royalGuardian.resourceStorage')]
    U = [dict(u, lv=u['level']) for u in a['upgrades'] if u['unlocked'] and not u['maxed'] and (u.get('slot') or 0) >= 0]
    tot = a['totalLevels']; goal = a['nextShelfAt']; bal = list(st); n = 0; k = left or day      # none left today = priced for tomorrow's pool
    price = lambda u: num(u['cost']) * (1 if left else .2) * num(u['costScaling']) ** (u['lv'] - u['level'])
    while n < k:
        ok = [u for u in U if u['lv'] < u['maxLevel'] and price(u) <= bal[u['costResourceIndex']]]
        if not ok: break
        u = min(ok, key=lambda u: price(u) / st[u['costResourceIndex']]); bal[u['costResourceIndex']] -= price(u); u['lv'] += 1; n += 1
    opens = [u for u in a['upgrades'] if u['shelfUnlockTotalLevels'] == goal]
    ex = exalt(D)
    return {'open': True, 'day': day, 'left': left, 'pool': bool(n or ex) or None, 'pool_order': ' and then '.join(filter(None, [ex and "Exalted Stamps on Tacular (1 buy)", n and f"Tastic's Royal Armory list ({n} buys)"])), 'n': n or None, 'when': 'today' if left else 'after the daily reset', 'total': tot, 'end': tot + n, 'goal': goal,
            'goal_what': ' and '.join(nice(u['name']) for u in opens) or 'the next shelf',
            'buys': ups((u['name'], u['level'], u['lv']) for u in sorted(U, key=lambda u: u['level'] - u['lv']) if u['lv'] > u['level']),
            'reach': 'gets you there' if tot + n >= goal else f'leaves {goal - tot - n} for tomorrow'}


def exalt(D):
    """One more Exalted Stamp use: only when the discount makes it affordable. Returns (from, to, discounted price, share of Stardust) or None."""
    left = pool(D)[1]; c = D.get('account.compass'); u = next(u for u in c['upgrades'] if u['name'] == 'Exalted_Stamps'); p = num(u['cost']) * (1 if left else .2); b = num(c['dusts'][u['x3']]['value'])
    return (u['level'], u['level'] + 1, p, p / b) if p <= b else None


def grimoire():
    """Full-price walk: the optimizer's own buys in the three older bones, then Bovinae into the next unlock. Costs = Toolbox getUpgradeCost."""
    D = load(); g = D.get('account.grimoire'); x = pool(D)[2]; bal = [num(b) for b in g['bones']]; tot = g['totalUpgradeLevels']
    U = {u['name']: dict(u, lv=u['level']) for u in g['upgrades'] if u['name'] != 'Ripped_Page'}
    B = ['Femurs', 'Ribcages', 'Craniums', 'Bovinae']; have = list(bal); H = hoards(g['upgrades'], B); floor = [KEEP * v if i in H else 0 for i, v in enumerate(have)]
    f = lambda u, L: L + (u['x1'] + L) * (u['x2'] + .01) ** L
    cost = lambda u: num(u['cost']) * x * f(u, u['lv']) / f(u, u['level'])
    def buy(u):
        nonlocal tot
        if tot < u['unlockLevel'] or u['lv'] >= u['x4'] or cost(u) > bal[u['boneType']] - floor[u['boneType']]: return False
        bal[u['boneType']] -= cost(u); u['lv'] += 1; tot += 1; return True
    goal = min((u for u in U.values() if not u['unlocked']), key=lambda u: u['unlockLevel'], default=None)
    P = [r for r in D.raw['account']['_zack']['plans']['grimoire']['rows']]
    if goal is None: return {'open': False}
    while tot < goal['unlockLevel']:      # cheapest level anywhere, as a share of the bone it uses
        ok = [u for u in U.values() if u['unlocked'] and u['lv'] < u['x4'] and cost(u) <= bal[u['boneType']] - floor[u['boneType']]]
        if not ok: break
        buy(min(ok, key=lambda u: cost(u) / num(g['bones'][u['boneType']])))
    cheap = [(u['name'], u['level'], u['lv']) for u in sorted(U.values(), key=lambda u: u['level'] - u['lv']) if u['lv'] > u['level']]
    spent = max(1 - bal[i] / num(b) for i, b in enumerate(g['bones'])); reached = tot >= goal['unlockLevel']; mid = {k: u['lv'] for k, u in U.items()}
    dmg = lambda: sum(num(u['bonus']) / u['level'] * u['lv'] if u['level'] else per * u['lv'] for u in U.values() if 'Total_Damage_in_Wraith' in u['description'] or 'Total_Damage_in_Wraith_form' in u['description'])
    w = next(u['bonus'] / u['level'] / u['x5'] for u in U.values() if u['name'] == 'Wraith_Destruction_III'); per = goal['x5'] * w; d0 = dmg()      # x5 = base bonus per level, w = the Writhing Grimoire multiplier
    if reached and 'Total_Damage_in_Wraith' in goal['description']:
        while buy(goal): pass
    for r in P:
        while U[r['name']]['lv'] < r['to'] and buy(U[r['name']]): pass
    rest = [(k, mid[k], u['lv']) for k, u in U.items() if u['lv'] > mid[k] and u is not goal]
    return {'open': True, 'total': g['totalUpgradeLevels'], 'cheap': ups(cheap), 'reached': (reached and bool(cheap)) or None, 'unlock': nice(goal['name']), 'unlock_at': goal['unlockLevel'], 'spent': spent * 100,
            'goal_lv': goal['lv'] or None, 'dmg': 100 * ((100 + dmg()) / (100 + d0) - 1), 'rest': ups(rest), 'end': tot, **held(H, B, have, bal, lambda n: U[n]['lv'])}


def compass():
    """Full-price walk. Paths first where the next tile makes dust, then the optimizer's dust buys, then its damage buys. Costs = Toolbox getUpgradeCost."""
    D = load(); c = D.get('account.compass'); x = pool(D)[2]; have = [num(d['value']) for d in c['dusts']]; bal = list(have)
    U = {u['name']: dict(u, lv=u['level']) for u in c['upgrades']}
    N = [d['name'] for d in c['dusts']]; H = hoards(c['upgrades'], N); floor = [KEEP * v if i in H else 0 for i, v in enumerate(have)]
    cost = lambda u: num(u['cost']) * x * num(u['x2']) ** (u['lv'] - u['level'])      # path upgrades add a tiny extra on top, far under 1%
    def buy(u):
        if u['lv'] >= u['x4'] or cost(u) > bal[u['x3']] - floor[u['x3']]: return False
        bal[u['x3']] -= cost(u); u['lv'] += 1; return True
    ex = exalt(D)
    if ex: bal[0] -= ex[2]      # taken first, with one of the day's discounted buys
    surv = next(g['list'] for g in c['groupedUpgrades'] if g['path'] == 'Survival'); p = U['Survival_Path']; new = []
    want = [i for i, u in enumerate(surv) if not u['unlocked'] and 'Extra_Dust' in u['description']]
    for i in want:      # a tile opens when its path level reaches its place in the path
        need = i - p['lv']
        if sum(cost(p) * num(p['x2']) ** j for j in range(need)) > .1 * bal[p['x3']]: break
        for _ in range(need): buy(p)
        new.append(surv[i]['name'])
    path = p['lv'] if p['lv'] > p['level'] else None
    for n in list(new) + [u['name'] for u in surv if u['unlocked'] and 'Extra_Dust' in u['description'] and not u['level']]:
        while cost(U[n]) <= .05 * have[U[n]['x3']] and buy(U[n]): pass
    opened = [(n, U[n]['level'], U[n]['lv']) for n in new if U[n]['lv'] > U[n]['level']]
    e = U['Elemental_Destruction']
    while cost(e) <= .01 * have[e['x3']] and buy(e): pass
    R = D.raw['account']['_zack']['plans']['compass']['rows']; dusty = [r for r in R if 'Dust' in U[r['name']]['description'] and 'Extra' in U[r['name']]['description']]
    def run(rows):
        s = {r['name']: U[r['name']]['lv'] for r in rows}
        for r in rows:
            while U[r['name']]['lv'] < r['to'] and buy(U[r['name']]): pass
        return [(k, v, U[k]['lv']) for k, v in s.items() if U[k]['lv'] > v]
    a, b = run(dusty), run([r for r in R if r not in dusty])
    order = {r['name']: -r['gain'] for r in R}
    b = [('Elemental_Destruction', e['level'], e['lv'])] * (e['lv'] > e['level']) + sorted(b, key=lambda r: order[r[0]])
    # Pulse's newest Exalted picks that are owned and not Exalted yet (Crystallin, Mason Jar, Card and Multitool are done); permanent, so named, never guessed
    st = {str(x.get('displayName')): (x.get('level') or 0, D.get('account.compass.exaltedStamps').get(k, {}).get(str(i))) for k, t in D.get('account.stamps').items() for i, x in enumerate(t)}
    pick = max((n for n in ('Violence_Stamp', 'Maxo_Slappo_Stamp') if st.get(n, (0, 1))[0] and not st[n][1]), key=lambda n: st[n][0], default=None)      # doubling pays more on the higher one (my read)
    return {'open': True, 'ex': ex and f'{ex[0]} -> {ex[1]}', 'ex_pct': ex and 100 * ex[3], 'ex_on': pick and nice(pick), 'ex_hold': (ex and not pick) or None, 'ex_use': (ex and pick) and True, 'ex_lv': pick and st[pick][0], 'path': path and f"{p['level']} -> {path}", 'opened': ups(opened), 'dust': ups(a), 'dmg': ups(b[:6]), 'bank': f'{have[0] / 1e12:.2f}T', **held(H, N, have, bal, lambda n: U[n]['lv'])}


def res(D, f):
    from batch4_review import res as r      # one freshness rule for every review: optimizer results up to 36h old
    return r(D, f)


def spelunking():
    """Dives from corgan's cave sim (3 characters on saved stamina), then Pulse's shop picks and POW with the amber in the bank. POW per depth = Toolbox getSpelunkingUpgradeBonus."""
    from score import NICK
    D = load(); s = D.get('account.spelunking'); J = res(D, 'spelunk')
    # same-day second pull keeps the morning's sim (T277): records and stamina come from this save, so a dive already done drops off
    was = {c['id']: c['record_depth'] for c in J['inputs']['caves']}; beat = {k: max(0, num(s['bestCaveLevels'][k]) - v) for k, v in was.items()}
    rows = [dict(r, newDepths=r['newDepths'] - beat.get(r['config']['cave'], 0)) for r in J['modes']['saved']['compare_caves']['rows']]
    rows = sorted((r for r in rows if r['newDepths'] >= 10), key=lambda r: -r['newDepths'])
    ch = sorted((dict(c, stamina=x['currentStamina']) for c, x in zip(J['inputs']['characters'], s['charactersStamina']) if x['isFull']), key=lambda c: -c['stamina']); nick = [NICK[c['name']] for c in ch]
    if 'Tastic' in nick: nick.remove('Tastic'); nick.insert(0, 'Tastic')      # his talents buff the run (Zack)
    # Tastic goes with the first group; the last cave gets the Overstim (Pulse), the rest follow by new depths
    deep = max(rows, key=lambda r: r['amber'], default=None); rows = ([deep] + [r for r in rows if r is not deep]) if deep else []
    dives = [(r, nick[3 * i:3 * i + 3]) for i, r in enumerate(rows) if len(nick) >= 3 * i + 3]
    U = {u['name']: dict(u, lv=u['level']) for u in s['upgrades']}; bank = left = num(s['currentAmber'])
    cost = lambda u: num(u['cost']) * num(u['x2']) ** (u['lv'] - u['level']) * (10 + u['lv']) / (10 + u['level'])
    def buy(u, cap=1):
        nonlocal left
        if u['lv'] >= u['x3'] or cost(u) > left * cap: return False
        left -= cost(u); u['lv'] += 1; return True
    for n in ('Uncanny_Ability_to_Find_Narrow_Passages', 'Deep_Pockets', 'Free_Refills'):
        while buy(U[n], .5 if n[0] == 'U' else .1): pass
    first = [(n, U[n]['level'], U[n]['lv']) for n in ('Uncanny_Ability_to_Find_Narrow_Passages', 'Deep_Pockets', 'Free_Refills') if U[n]['lv'] > U[n]['level']]
    keys = ('Overstim_Meter', 'Rope_Subsidy', 'Jobs_All_Done', 'Critical_Impact')
    keep = left / 2; left -= keep      # half on POW for this dive, half on Pulse's four: my read
    tools = [n for n in U if n in ('The_Reliable_Mace', 'The_Sturdy_Mallet', 'The_Risque_Flail', 'The_Unaffiliated_Warhammer')]
    per = {n: num(U[n]['bonus']) / U[n]['level'] for n in tools + ['Discovering_the_POW', 'Depthing_the_POW', 'Hauling_the_POW', 'Learning_the_POW']}
    tb = lambda: 100 + sum(num({'The_Reliable_Mace': 2, 'The_Sturdy_Mallet': 5, 'The_Risque_Flail': 10, 'The_Unaffiliated_Warhammer': 30}[n]) * U[n]['lv'] for n in tools)
    def gain(n):
        u = U[n]
        if n in tools: return math.log1p({'The_Reliable_Mace': 2, 'The_Sturdy_Mallet': 5, 'The_Risque_Flail': 10, 'The_Unaffiliated_Warhammer': 30}[n] / tb())
        return math.log1p(per[n] / ((0 if n == 'Learning_the_POW' else 100) + per[n] * u['lv']))
    g = 0
    while True:
        ok = [n for n in per if cost(U[n]) <= left]
        if not ok: break
        n = max(ok, key=lambda n: gain(n) / cost(U[n])); g += gain(n); buy(U[n])
    pow_b = [(n, U[n]['level'], U[n]['lv']) for n in per if U[n]['lv'] > U[n]['level']]
    left += keep
    while True:      # keep the four level in price
        n = min(keys, key=lambda n: cost(U[n]))
        if not buy(U[n]): break
    big = [(n, U[n]['level'], U[n]['lv']) for n in keys if U[n]['lv'] > U[n]['level']]
    d0 = s['totalBestCaveLevels']; new = sum(r['newDepths'] for r, _ in dives); pct = U['Unexplainable_daily_Amber_Gains_to_satiate_the_playerbase']['level'] * 4 / 100
    hauls = [num(h) for h in s['biggestHauls']]; day = pct * sum(hauls); one = dives[0] if dives else None
    after = pct * (sum(hauls) + max(0, one[0]['amber'] - hauls[one[0]['config']['cave']])) if one else None
    ne = s['chapters'][3][3]
    return {'open': True, 'first': ups(first), 'pow': ups(pow_b), 'pow_x': (math.exp(g) - 1) * 100, 'big': ups(big), 'dive': one and one[0]['label'], 'party': one and ', '.join(one[1]), 'depth': one and one[0]['depth'], 'new1': one and one[0]['newDepths'],
            'bank_x': one and one[0]['amber'] / bank, 'daily_x': one and after / day, 'more': '; then '.join(f"{r['label']} with {', '.join(p)} (about +{r['newDepths']:.0f} depths)" for r, p in dives[1:]) or None,
            'new': new, 'depth_pow': 100 * ((2 + (d0 + new) / 100) / (2 + d0 / 100) - 1), 'overstim': s['overstimEffectiveLevel'], 'no_escape': ne['level']}


def worship():
    """Speaks up only when the optimizer's own tower layout beats a record by 10+ waves, or someone's charge is about to cap."""
    from score import NICK
    D = load(); J = res(D, 'worship'); live = {c['name']: num(c['worship']['currentCharge']) for c in D.raw.get('characters') or D.raw['charactersData']}      # charge from this save, sim from today's run (T277)
    best = None
    for t in J['all_trials']:
        r = max(t['rows'], key=lambda r: r['mean_wave']); up = r['mean_wave'] - r['best']
        if up >= 10 and live[r['name']] >= r['charge'] and (not best or up > best[0]): best = (up, t['name'].split(' - ')[-1], NICK[r['name']], r['best'], r['mean_wave'])
    full = [NICK[c['name']] for c in J['characters'] if live[c['name']] >= .9 * c['overview']['charge_max']]
    w = [t['maxWave'] for t in D.get('account.totems')]
    return {'open': sum(w) / len(w) < 160, 'avg': sum(w) / len(w), 'push': bool(best) or None, 'map': best and best[1], 'who': best and best[2], 'rec': best and best[3], 'sim': best and best[4], 'full': ', '.join(full) or None}


if __name__ == '__main__':
    for f in (armory, grimoire, compass, spelunking, worship): print(f.__name__, json.dumps(f(), indent=1))
