"""Traps, Refinery, Royal Guardian, Emperor, Killroy, Coral Kid, Prisma, Menagerie, Equinox, Atom Collider, Clamworks, Minehead, Legend Talents
(T277 batch 5, Claude's review). Toolbox parser on the save + the optimizer results, no guesses. Systems where the review just agrees with
the optimizer's line use agree()."""
import datetime, json, math, re
from data import Data, ROOT, SNAPS, load
from batch4_review import nice, num, res, short


def agree():
    return {'open': True}


def merit(D):
    """(Statues running now, Statues leading the vote, its vote %). The vote decides next week's bonus."""
    v = D.get('account.voteBallot'); M = v['meritocracyBonuses']; st = next(i for i, x in enumerate(M) if 'All_of_your_Statues' in x['description'])
    up = [x for x in M if x.get('active')]; pct = lambda x: num(x.get('percent'))
    return 'All_of_your_Statues' in v['selectedMeritocracyBonus']['description'], bool(M[st].get('active')) and pct(M[st]) == max(map(pct, up)), pct(M[st]), 1 + num(M[st]['bonus']) / 100


def traps():
    """Vial critters one box can finish go first (on Totle's idle EXP traps), shinies only in a shiny week."""
    import trapplan
    D = load(); L = trapplan.plan()['lines']; T = res(D, 'traps')['chars']; v = D.get('account.voteBallot')
    jobs = [m.groups() for m in (re.match(r'Put (\d+) traps? on (.+?) \((.+?)\) for (.+?) (\d+) -> (\d+)$', x['text']) for x in L if x['kind'] == 'vial') if m]
    jobs.sort(key=lambda j: (int(j[5]) != 13, int(j[0])))      # a vial reaching 13 is the creators' target, so it goes first
    ex = next((x['text'].split(':')[0] for x in L if x['kind'] == 'switch'), None); short_ex = {'Autistotle': 'Totle'}.get(ex, ex)
    due = max((t['hours_left'] for c in T for t in c['saved_traps'] if c['name'] != 'Autistotle'), default=0); at = datetime.datetime.fromtimestamp(D.save_time if D.save_time < 1e11 else D.save_time / 1000, datetime.timezone.utc) + datetime.timedelta(hours=due)
    from zoneinfo import ZoneInfo
    day = at.astimezone(ZoneInfo('America/New_York')).strftime('%a %-I%p').replace('AM', 'am').replace('PM', 'pm')
    shiny = 'Shiny_Critters' in v['selectedMeritocracyBonus']['description']
    return {'open': True, 'jobs': bool(jobs) or None, 'list': ', '.join(f"{n} on {c} ({vi} {a} to {b})" for n, c, _, vi, a, b in jobs), 'n': sum(int(j[0]) for j in jobs), 'ex': short_ex, 'day': day, 'shiny': shiny or None}


def refinery():
    D = load(); S = D.get('account.refinery.salts')
    full = [s for s in S if s.get('unlocked') and num(s['refined']) >= .999 * num(s['powerCap'])]; fill = [s for s in S if s.get('unlocked') and s not in full]
    auto = [s for s in S if s.get('unlocked') and num(s.get('autoRefinePercentage')) > 0 and s['saltName'] in ('Redox_Salts', 'Spontaneity_Salts', 'Dioxide_Synthesis', 'Purple_Salt')]
    n = lambda l: ', '.join(nice(s['saltName']) for s in l)
    return {'open': True, 'full': ', '.join(f"{nice(s['saltName'])} {s['rank']} to {s['rank'] + 1}" for s in full) or None, 'fill': n(fill) or 'none', 'auto': n(auto) or None}


def royal():
    """Outposts under Barracks 3 save their points for it, the rest go to Greater Education. Points can't be refunded."""
    D = load(); J = res(D, 'royal'); left = {r['mapIdx']: r['pointsLeft'] for r in J['tabs']['outpost_rows']}; O = D.get('account.royalGuardian.outposts')
    low = [o for o in O if o['expandedBarracks'] < 3]; done = [o for o in O if o['expandedBarracks'] >= 3 and left.get(o['mapIndex'], 0) > 0]
    top = sorted((o for o in low if left.get(o['mapIndex'], 0) >= 10), key=lambda o: -left[o['mapIndex']])[:3]
    return {'open': True, 'low': len(low) or None, 'all': len(O), 'top': ', '.join(f"{o['name']} ({left[o['mapIndex']]})" for o in top) or None, 'done': ', '.join(o['name'] for o in done) or None}


def emperor():
    """Attempts go off in a Statues week. If they'd hit the cap first, only the overflow gets used."""
    D = load(); e = D.get('account.emperor'); now, lead, pct, x = merit(D); a, cap = e['attempts'], e['maxAttempts']; nx = e['upcomingBonuses'][0]
    C = next(c for c in res(D, 'crafts')['characters'] if c['name'] == 'Autistocat')['crafts']; w = next((c for c in C if c['item'].startswith('Brimstone') and c['slot'] == 1), None)
    full = a >= cap - 1
    return {'open': True, 'go': (now and a) or None, 'hold': (lead and not now and not full) or None, 'spill': (not now and full) or None, 'use': (not now and not lead and not full and a > 0) or None, 'a': a, 'cap': cap, 'top': e['highestEmperorShowdown'],
            'next': f"{nx['level']} ({nice(nx['bonus'])})", 'pct': pct, 'x': x, 'staff': w and w['item'], 'dmg': next((g['gain_pct'] for g in w['gains'] if g['stat'] == 'damage'), None) if w else None}


def killroy():
    """Zack's call (T186): Skulls to 18 first. Also counts this week's mobs that are new for the Killroy Prime dream."""
    D = load(); J = res(D, 'killroy'); U = {u['name']: u['level'] for u in J['upgrades']}; K = {m['rawName']: num(m.get('killRoyKills')) for m in D.get('account.killroy.list')}
    dream = next((c for c in D.get('account.equinox.challenges') if c.get('active') and 'HALF_of_monsters' in c['label']), None); new = sorted({r['monster'] for r in J['results'] if K.get(r['monster'], 0) < 100})
    big = next((c for c in D.get('account.equinox.challenges') if c.get('active') and '2000_kills_in_a_single_Killroy' in c['label']), None)
    return {'open': True, 'resp': (U['Skulls'] < 18 and U['Respawns'] < 40) or None, 'rlv': U['Respawns'], 'best': f"{big['current']:,} of {big['goal']:,}" if big else 'done', 'skulls': U['Skulls'] < 18 or None, 'lv': U['Skulls'], 'dream': (dream and len(new)) or None, 'have': dream and dream['current'], 'goal': dream and dream['goal']}


def coralkid():
    D = load(); J = res(D, 'coralkid'); u = next(x for x in J['upgrades'] if x['index'] == 2)
    week = 'Divinity_PTS' in D.get('account.voteBallot.selectedBonus')['0'] and J['rank_up'] and J['points'] < J['offering_plan']['rankEstimate']['paidEstimate']
    return {'open': bool(u['unlocked']), 'week': week or None, 'wx': 1 + num(D.get('account.voteBallot.selectedBonus')['bonus']) / 100, 'buy': u['cost'] < .01 * J['points'] or None, 'lv': u['level'], 'next': u['level'] + 1, 'cost': short(u['cost']), 'pct': 100 * u['cost'] / J['points'], 'a': u['effect_before'], 'b': u['effect_after']}


def prisma():
    """Permanent picks: Griffy's first two are done, so the next ones wait on Zack. Never picks by itself."""
    D = load(); n = int(num(D.get('account.alchemy.prismaFragments')) // 10); J = json.load(open(ROOT / 'results' / 'corgan' / 'prisma.json'))
    S = {r['name']: r['status'] for c in J['cauldrons'] for r in c['rows']}; op = [x for x in ('Warriors Rule', 'Double Pagey') if S.get(x) == 'ready']
    return {'open': bool(op), 'n': n or None, 'both': (n >= len(op) == 2) or None, 'one': (0 < n < len(op) or (n and len(op) == 1)) or None, 'first': op[0] if op else None, 'left': n - len(op), 'op': ' and '.join(op), 'griffy': all(S.get(x) == 'already' for x in ('Diamond Chef', 'Laaarrrryyyy'))}


def menagerie():
    """Cheap Cooking Speed now, then save for Lumi/hr. Next shell = the mission that gets there first at the pace measured between saves."""
    D = load(); m = D.get('account.menagerie'); B = m['boosts']; lumi, rate = num(m['lumi']), num(m['lumiRate']); cook = next(b for b in B if 'Cooking_Speed' in nice(b['description']).replace(' ', '_')); up = next(b for b in B if 'boosts Lumi' in nice(b['description'])); P = {x['name']: x for x in m['missions'] if x.get('visible')}
    t = lambda s: datetime.datetime.strptime(s, '%Y%m%dT%H%M'); old = None
    for d in sorted(p.name for p in SNAPS.glob('2*')):
        if 2 <= (t(D.stamp) - t(d)).total_seconds() / 86400 <= 3.5 and (SNAPS / d / 'tb_parsed.json.gz').exists(): old = d; break
    best = None
    if old:
        Q = {x['name']: x for x in Data(old).get('account.menagerie')['missions']}; days = (t(D.stamp) - t(old)).total_seconds() / 86400
        E = [((x['requirement'] - x['progress']) / ((x['progress'] - Q[n]['progress']) / days), n, x) for n, x in P.items() if n in Q and x['progress'] > Q[n]['progress'] and x['requirement'] > x['progress'] and x['requirement'] >= 100 and not x.get('isLogScale')]
        best = min(E, key=lambda e: e[0]) if E else None
    gate = next((b for b in B if b['rankRequired'] == m['rank'] + 1), None); c = cook['cost']
    return {'open': True, 'cook': (lumi >= c and c <= 12 * rate) or None, 'cost': c, 'ch': c / rate, 'cx': f"{1 + cook['value'] / 100:.0f}x to {1 + (cook['value'] + cook['perLevel']) / 100:.0f}x", 'claim': ', '.join(nice(n) for n, x in P.items() if x.get('canClaim')) or None,
            'save': (up['cost'] > lumi) or None, 'buy': (up['cost'] <= lumi) or None, 'ucost': up['cost'], 'days': max(0, up['cost'] - (lumi - (c if lumi >= c else 0))) / rate / 24, 'one': (best and m['shellReq'] - m['shells'] == 1) or None, 'what': best and nice(best[1]), 'to': best and best[2]['requirement'], 'at': best and best[2]['progress'], 'sd': best and best[0],
            'rank': m['rank'] + 1, 'gate': gate and nice(gate['description']).replace('1.00x ', '').split(' per ')[0], 'gcost': gate and gate['cost']}


def equinox():
    """Bars go to Equinox Symbols until it's maxed."""
    u = {x['name']: x for x in load().get('account.equinox.upgrades')}; s = u['Equinox_Symbols']; e = load().get('account.equinox')
    return {'open': bool(s['unlocked']) and s['lvl'] < s['maxLvl'], 'lv': s['lvl'], 'max': s['maxLvl'], 'h': e['chargeRequired'] / e['chargeRate'], 'full': e['currentCharge'] >= .99 * e['chargeRequired'] or None, 'notfull': e['currentCharge'] < .99 * e['chargeRequired'] or None}


def atoms():
    """How far each cheap growth atom goes on 5% of the particles (Toolbox cost: (x3 + x1 x level) x x2^level / discounts)."""
    D = load(); a = D.get('account.atoms'); have = num(a['particles']); buys = []; spent = 0
    for x in a['atoms']:
        if x['rawName'] not in ('Atom11', 'Atom12', 'Atom13', 'Atom14') or x['locked']: continue
        k = x['cost'] / ((x['x3'] + x['x1'] * x['level']) * x['x2'] ** x['level']); l, s = x['level'], 0      # k = the live discount
        if abs(k / num(a['costCut']['multi']) - 1) > .02: raise ValueError(f"atom cost formula off for {x['name']}")
        while l < x['maxLevel'] and s + k * (x['x3'] + x['x1'] * l) * x['x2'] ** l <= .05 * have: s += k * (x['x3'] + x['x1'] * l) * x['x2'] ** l; l += 1
        if l > x['level']: buys.append(f"{nice(x['name']).split(' - ')[0]} {x['level']} to {l}"); spent += s
    return {'open': True, 'buys': ', '.join(buys) or None, 'spent': short(spent), 'have': short(have), 'pct': 100 * spent / have}


def clam():
    c = load().get('account.clamWork'); p, cost = num(c['ownedPearls']), num(c['promotionCost'])
    return {'open': True, 'go': p >= cost or None, 'hold': p < cost or None, 'cost': short(cost), 'have': short(p), 'odds': f"{1 / c['promotionChance']:.0f}", 'lv': c['workerClass'] + 1}


def minehead():
    """Pulse's picks first (Final Round Fury, Grid Expansion, Numbahs), what's left goes to Base Damage II."""
    D = load(); m = D.get('account.minehead'); U = {u['name']: u for u in m['upgrades']}; cash = num(m['mineCurrency']); buys = []
    for n in ('Final_Round_Fury', 'Grid_Expansion', 'Numbahs'):
        u = U[n]
        if u['level'] < u['maxLevel'] and num(u['cost']) <= cash: cash -= num(u['cost']); buys.append(f"{nice(n)} to {u['level'] + 1}")
    b = num(U['Base_Damage_II']['cost'])
    return {'open': True, 'buys': ', '.join(buys) or None, 'rest': (cash >= b and buys and True) or None, 'left': short(cash), 'wait': (not buys and True) or None, 'need': short(num(U['Final_Round_Fury']['cost'])), 'have': short(num(m['mineCurrency'])), 'tries': m['dailyTriesLeft'], 'beat': m['opponentsBeat']}


def legend():
    """Three late talents worth starting: the first point in each new minigame talent pays more than any later one."""
    L = load().get('account.legendTalents'); T = {t['name']: t['level'] for t in L['talents']}; p = L['pointsLeftToSpend']; mh, je = T['Minehead_My_Beloved'], T['Two_Time_Jelly_Operation']; out = []
    while p > 0 and (mh < 6 or je < 6):      # first point each, then finish Minehead's next depth charge, then Jelly's next slot
        if mh == 0 or (je > 0 and mh <= je + 1 and mh < 6) or je >= 6: mh += 1; out.append('m')
        else: je += 1; out.append('j')
        p -= 1
    return {'open': True, 'pts': len(out) or None, 'how': ' and '.join(f"{out.count(k)} in {n}" for k, n in (('m', 'Minehead My Beloved'), ('j', 'Two Time Jelly Operation')) if out.count(k))}


if __name__ == '__main__':
    for f in (traps, refinery, royal, emperor, killroy, coralkid, prisma, menagerie, equinox, atoms, clam, minehead, legend):
        try: print(f.__name__, json.dumps(f(), default=str))
        except Exception as e: print(f.__name__, 'FAILED', type(e).__name__, e)
