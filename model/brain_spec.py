"""Approved spec lines (T200, A: Zack "Approve", docs/spec-approved-T200.md). Section numbers below = that file.

Called by model/brain.py after its adapters. Two jobs:
  1. retire(): drops older lines an approved section replaces, so nothing shows twice or against the spec.
  2. LINES: one function per section, built only from the save (model/data.py) and results/corgan/*.json.
     A function that can't read its data raises; brain.py lists it as a read error, never a guess.
Sections that still need a new scorer are in TODO and are named on the output.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / 'results' / 'corgan'

TODO = ['2 Super Talents where-to-spend',
        '20 wish ranking', '21 Slab shortest grinds', '22 land rank reset compare + bean trade lose/get/buy-after', 
        '25 Beanstalk drop maps', 
        '45 card parks', '47 Storage sources', '51 new cogs', '8/15/39 earnable list + golden vine']


def _res(name):
    return json.load(open(RES / f'{name}.json'))


def _data():
    from model import data as D
    return D.load()


def _short(n):
    from brain import short
    return short(n)


def _nice(s):
    return str(s).replace('_', ' ').replace('|', ' ').strip()


def _hrs(h):
    if h < 1: return f"{max(1, round(h * 60))} min"
    return f"{h:.1f}h" if h < 10 else (f"{h:.0f}h" if h < 72 else f"{h / 24:.0f} days")


def retire(acts):
    """Older lines replaced by an approved section."""
    out = []
    for a in acts:
        s, t = a['system'], a['text']
        if s == 'Cogs' and 'conexp' not in t: continue                     # 51: only the Construction lock's goal (corgan default)
        if s == 'Sneaking': continue                                       # 23: no twin placement
        if s == 'Refinery': continue                                       # 3: one line per salt, built below
        if s in ('God Rank', 'Coral Kid'): continue                        # 16/17: rebuilt in divinity_points through the spend step
        if s == 'Emperor': continue                                        # 26: "X of N" every day, built below
        if s == 'Beanstalk': continue                                      # 25: full missing list, built below
        if s == 'Gaming' and re.search(r'harvest|log|shovel|snail|squirrel', t, re.I): continue   # 19
        if s == 'Minehead' and re.search(r'tries|try', t, re.I): continue   # 33: tries only when win chance > 0
        if s == 'Farming' and 'trade crops for beans' in t: continue        # 22 / T141: hidden until lose/get/buy-after is computed
        if s in ('Grimoire', 'Compass', 'Tesseract', 'Summoning', 'Gaming', 'Vault', 'Sushi', 'Advice Fish'): continue   # 19, 24, 32, 38, 41, 43: buy-order lists built below
        if s == 'Cooking': continue                                        # 11: push plan built below
        if s == 'Royal Guardian': continue                                 # 42: low-attention plan, built below
        if s == 'Printer' and a['who'] == 'Tachio': continue               # T189: no sample-size line for Tachio
        a = dict(a)
        for k in ('text', 'why'):                                          # nicknames only
            for fn, nk in NICKS().items(): a[k] = (a.get(k) or '').replace(fn, nk)
        if s == 'Cogs': a['text'], a['why'] = cog_text(a)
        if s == 'Research': a['who'] = 'Totle'                             # 27
        if s in ('Sailing',): a['who'] = 'Ticles'                          # 18
        if s in ('Minehead', 'Glimbo'): a['who'] = 'Ticles'                # 33, 34
        if s == 'Coral Kid': a['who'] = 'Bish'                             # 17
        if s == 'Spelunking': a['who'] = 'Tastic'                          # 29
        out.append(a)
    return out


def NICKS():
    from brain import FULL
    return FULL


def cog_text(a):
    n = re.search(r'\((\d+) moves\)', a['text']); g = re.search(r'\+([\d.]+)% conexp', a['why']); b = re.search(r'build (-?[\d.]+)%', a['why'])
    return (f"Cogs: rearrange the board for construction EXP ({n.group(1)} moves)" if n else a['text'],
            (f"+{float(g.group(1)):.0f}% construction EXP" + (f", build speed drops {abs(float(b.group(1))):.0f}%" if b and float(b.group(1)) < 0 else '')) if g else a['why'])


# ---------------- sections ----------------

def super_talents(act, full):                                              # 2
    """Spec 2 (A: Zack T200): one line with the unspent count; where to spend only with a creator source.
    Picks = model/supertalents.py (Griffy 2025-11-28 per-class guide + Pulse), its order, only talents the character has points in."""
    D = _data(); out = []
    try:
        import supertalents as ST; picks = ST.build()
    except Exception:
        picks = {}
    for c in D.characters:
        n = c.get('superTalentLeftToSpend')
        if not n: continue
        nm = full.get(c['name'], c['name']); why = 'unspent on the save'
        where = []
        for r in (picks.get(nm) or picks.get(c['name']) or {}).get('presets', []):
            if r.get('picks'):
                where.append(f"preset {r['preset']} ({'skilling' if r['role'] == 'skill' else 'fighting'}): " + ', '.join(p for p, _ in r['picks']))
        if where: why = 'Griffy/Pulse picks, in their order: ' + '; '.join(where)
        out.append(act(nm, 'Super Talents', f"Super Talents: you have {n} point{'s' if n != 1 else ''} to spend", why, 2, 0, 'save', D_utc()))
    return out


CORE = {'credited-kills-per-hour': 'kills', 'drop-rate': 'drop rate', 'class-exp-per-hour': 'class EXP', 'coin-multi': 'coins', 'damage': 'damage'}


def _skills_that_count():
    """Skill stats that count for books: the skill of the main goal and of its chain steps (code-picked every pull), nothing hand-listed."""
    import brain
    _, top = brain.needs()
    names = {top['section']} if top else set()
    ch = brain.chain(top, brain.graph(), brain.howto(), brain.open_levers()) if top else None
    for s in (ch or {}).get('steps') or []: names.add(s['from'].replace('_', ' ').title())
    return {n.lower() for n in names}


def library(act, full):                                                    # 1: one book = jump to the max library level (Zack buys the full max book)
    """Both talent presets; only talents already at their book cap (below cap = needs points, not a book). Order = best single gain among
    CORE stats + the main goal's skills. 55 = top 5 x 11 (fewer when a character has fewer scored books)."""
    d = _res('books'); skills = _skills_that_count(); best, meta, un = {}, {}, {}
    for sk in ('talents', 'talents_other_preset'):
        S = d['systems'].get(sk)
        if not S: continue
        rows = {r['key']: r for r in S['rows']}
        for r in S.get('no_stat_effect') or []: un.setdefault(r['char'], set()).add(r['name'])
        for c in S['characters']:
            for st in c['stats']:
                lab = CORE.get(st['stat']) if not st.get('skill') else (f"{st['skill']} {st['stat'].replace('skill-', '').replace('exp', 'EXP')}" if st['skill'].lower() in skills else None)
                if not lab: continue
                for r in st['ranked_by_gain_per_cost']:
                    k = (c['idx'], full.get(c['name'], c['name']), r['name'])
                    if r['gain_pct'] >= 0.1 and r['gain_pct'] > best.get(k, (0,))[0]: best[k] = (r['gain_pct'], lab); meta[k] = rows[r['key']]
    picks = []
    for idx in {k[0] for k in best}:
        picks += sorted(((g, lab, k) for k, (g, lab) in best.items() if k[0] == idx), key=lambda x: -x[0])[:5]
    picks.sort(key=lambda x: -x[0]); by = {}
    cap = lambda n: ' '.join(w[:1].upper() + w[1:].lower() for w in n.split(' '))
    for i, (g, lab, k) in enumerate(picks, 1):
        r = meta[k]
        by.setdefault((k[0], k[1]), []).append(f"#{i} {cap(r['name'])}, book to {r['book_to']}: +{g:.3g}% {lab}" + (' (other preset)' if r.get('other_preset') else '') + f", takes {r['points_needed']} points")
    return [act(nick, 'Library', f"Library: top {len(L)} books", f"ranked out of {len(picks)} on the account, by what the full book gives once the points are in"
                + (f"; {len(un.get(idx, ()))} talents can't be scored" if un.get(idx) else ''), 3, -5, 'books.json', d['save_utc'], items=L) for (idx, nick), L in by.items()]


def lab_chips(act, full):                                                  # 12: chips for what each character is doing now, spares allocated once
    """Activity = the save's afkType: a skill scores that skill's EXP/efficiency/AFK rows, FIGHTING or idle scores the CORE combat stats.
    A swap counts at +0.1% or more with nothing that counts dropping past -0.1%. Spare chips (Repository) are shared, so swaps are taken
    best-first across all 11 and each spare is used once; swaps left over feed the rotation buy line in lab_shop()."""
    d = _res('books'); D = _data(); S = d['systems']['lab_chips']
    act_of = {c['name']: (c.get('afkType') or '') for c in D.characters}
    spare = {}
    for r in S['rows']: spare[r['name'].split(' for ')[0]] = r.get('spare') or 0
    cand = []
    for c in S['characters']:
        a = act_of.get(c['name'], ''); skill = a.title() if a and a.upper() not in ('FIGHTING', 'NOTHING') else None
        tot, names = {}, {}
        for st in c['stats']:
            if skill: lab = f"{skill} {st['stat'].replace('skill-', '').replace('-', ' ')}" if (st.get('skill') or '').lower() == skill.lower() else None
            else: lab = CORE.get(st['stat']) if not st.get('skill') else None
            if not lab: continue
            for r in st['ranked_by_gain_per_cost']: tot.setdefault(r['key'], {})[lab] = r['gain_pct']; names[r['key']] = r['name']
        for k, g in tot.items():
            if max(g.values()) >= 0.1 and min(g.values()) > -0.1:
                lab = max(g, key=g.get); new, old = names[k].split(' for ')
                cand.append((g[lab], c['name'], new, old, lab, skill))
    cand.sort(key=lambda x: -x[0]); done, out, unmet = set(), [], []
    for g, nm, new, old, lab, skill in cand:
        if nm in done: continue
        if spare.get(new, 0) < 1: unmet.append((g, nm, new, lab)); continue
        spare[new] -= 1; done.add(nm); who = full.get(nm, nm)
        out.append(act(who, 'Lab', f"Lab: swap {old} for {new}" if old != 'empty' else f"Lab: put {new} in the empty chip slot",
                       f"+{g:.3g}% {lab} while {('AFK on ' + skill) if skill else 'fighting'}, nothing that counts drops; spare chip from the Repository", 3, 1, 'books.json', d['save_utc']))
    lab_chips.unmet = [u for u in unmet if u[1] not in done]
    return out


def lab_shop(act, full):                                                   # 12: rotation chips worth buying + missing jewels as targets
    if not hasattr(lab_chips, 'unmet'): lab_chips(lambda *a, **k: None, full)
    D = _data(); L = D.get('account.lab'); chips = {c['index']: c for c in L['chips']}; utc = D_utc(); out = []
    def need(reqs):
        parts = []
        for r in reqs:
            raw, n = r.get('rawName', ''), _nice(r.get('name'))
            if raw.startswith('CookingSpice'): parts.append(f"{_short(r['amount'])} {n} spice")
            elif raw.startswith('CookingM'): parts.append(f"{_short(r['amount'])} {n}")
            else: parts.append(f"{_short(r['amount'])} {n} (have {_short(D.item_count(raw))})")
        return ', '.join(parts)
    for i in L.get('currentRotation') or []:
        c = chips.get(i)
        if not c: continue
        nm = _nice(c['name']); want = [u for u in lab_chips.unmet if u[2] == nm]
        if not want: continue
        g, who, _, lab = want[0]
        out.append(act('Cat', 'Lab', f"Lab shop: buy {nm} while it's in the rotation",
                       f"{full.get(who, who)} gains +{g:.3g}% {lab} and no spare is left" + (f" ({len(want)} characters want one)" if len(want) > 1 else '') + f"; needs {need(c['requirements'])}",
                       3, 1, 'save + books.json', utc))
    miss = [j for j in L['jewels'] if not j.get('acquired')]
    if miss:
        out.append(act('Cat', 'Lab', f"Lab: {len(miss)} jewels not owned yet", "target list with what each needs; not scored (no jewel gain adapter)", 3, -5, 'save', utc,
                       items=[f"{_nice(j['name'])} ({_nice(j['description'])}): needs {need(j['requirements'])}" for j in miss]))
    return out


def refinery(act, full):                                                   # 3
    d = _res('refinery'); items, dry = [], []
    for r in d.get('salts') or []:
        if not r.get('unlocked'): continue
        nm = _nice(r['salt'])
        if r.get('action') == 'rank up':
            items.append(f"{nm}: " + (f"full, rank it up ({r['rank']} to {r['rank'] + 1})" if r.get('rank_up_ready') else 'let it fill, then rank up'))
        elif r.get('action') == 'hold':
            items.append(f"{nm}: " + ('keep collecting, ' + (f"{_nice(r['limited_by']['name'])} has to catch up first" if r.get('limited_by') else 'not safe to rank yet')
                                      if r['rank'] >= r['max_safe_rank'] else 'let it fill, then rank up'))
        else:
            items.append(f"{nm}: keep collecting, it's ranked ahead of what feeds it")
        h = r.get('hours_until_dry')
        if isinstance(h, (int, float)) and h < 24: dry.append(f"{nm} runs out of {_nice(r.get('first_dry_mat'))} in {_hrs(h)}")
    out = [act('Global', 'Refinery', 'Refinery: what to do with each salt', '; '.join(dry) or 'no salt runs dry in the next day', 0, 0,
               'refinery.json', d['save_utc'], items=items)]
    for who in ('Tastic', 'Matic'):
        out.append(act(who, 'Refinery', 'Refinery: use Refinery Throttle', 'daily, your call', 2, 0, 'refinery.json', d['save_utc']))
    return out


CANDY_OK = lambda w: w < 7                                                 # 4: candy can't be used in W7 (Zack T200)


def death_note(act, full):                                                 # 4
    d, afk = _res('deathnote'), _res('afk')
    rows = [(w['world'] if isinstance(w.get('world'), int) else i + 1, r) for i, w in enumerate(d['worlds']) for r in w['rows'] if not r['eclipsed']]
    best = {}
    for c in afk['characters']:
        for m in c['maps']:
            if (m.get('survivability') or 0) < 100 or m.get('partial') or not m.get('kill_credit'): continue
            rate = m['kill_credit'] / m['claim_hours']
            if rate > best.get(m['mapIdx'], (0,))[0]: best[m['mapIdx']] = (rate, full.get(c['name'], c['name']), m['map'], m['world'])
    timed = []
    for w, r in rows:
        b = best.get(r['map_idx'])
        if b: timed.append((r['kills_to_eclipse'] / b[0], r, b))
    timed.sort(key=lambda x: x[0])
    items = []
    for h, r, (rate, who, mp, w) in timed[:5]:
        s = f"{r['name']} (W{w} {mp}): {who}, {_hrs(h)}, {_short(r['kills_to_eclipse'])} kills left"
        if CANDY_OK(w) and h <= 4: s += f", or {max(1, -(-h // 1)):.0f} one-hour candies"
        items.append(s)
    if not rows: return []
    no = len(rows) - len(timed)
    return [act('Global', 'Death Note', f"Death Note: {len(items)} of {len(rows)} eclipses left, quickest first",
                "corgan's AFK kill credit, not yet checked against a real claim" + (f"; {no} have no safe AFK map yet" if no else ''), 3, 0,
                'deathnote.json', d['save_utc'], items=items)]


def prayers(act, full):                                                    # 5
    p = [x for x in _data().get('account.prayers') if (x.get('level') or 0) < (x.get('maxLevel') or 0)]
    return [act('Global', 'Prayers', 'Prayers: ' + ', '.join(_nice(x['name']) for x in p) + ' can go higher', 'new max level or new prayer', 2, 0, 'save', D_utc())] if p else []


def armor(act, full):                                                      # 7
    s = _data().get('account.armorSmithy.sets'); s = list(s.values()) if isinstance(s, dict) else s
    miss = [x for x in s if not x.get('unlocked')]
    return [act('Global', 'Armor Smithy', 'Armor Smithy: finish the ' + ', '.join(_nice(x['setName']).replace(' SET', '').title() for x in miss) + ' set',
                'reminder: ' + '; '.join(_nice(x['description']) for x in miss), 3, 0, 'save', D_utc())] if miss else []


def breeding(act, full):                                                   # 10
    u = _res('upgrades'); s = u['systems']['breeding']
    rows = [r for r in s['rows'] if r.get('cost_currency') == 'shiny EXP' and 'Faster Shiny' in (r.get('effect') or '')
            and r['level'] < r['max_level'] and r.get('cost')]
    if not rows: return []
    def per(r): return float(re.match(r'([\d.]+) per level', r['effect']).group(1))
    rows.sort(key=lambda r: r['cost'] / per(r))
    out, b = [], rows[0]
    on = max((r for r in s['rows'] if r.get('cost_currency') == 'shiny EXP'), key=lambda r: r.get('on_fence') or 0)
    if not b.get('on_fence'):
        why = f"next level is +{per(b):g}% shiny speed for {_short(b['cost'])} EXP"
        if on.get('on_fence') and on.get('cost'):
            why += f"; {on['name']} ({on['on_fence']} on the fence) needs {_short(on['cost'])}" + (' for the same' if 'Faster Shiny' in on['effect'] and per(on) == per(b) else '')
        if rows[1:3]: why += '. After that: ' + ', '.join(f"{r['name']} ({_short(r['cost'])})" for r in rows[1:3])
        out.append(act('Tacular', 'Breeding', f"Breeding: put {b['name']} on the shiny fence", why, 2, 0, 'upgrades.json:breeding', u['save_utc']))
    out += _territory_swaps(act)
    t = [x for c in _data().characters if full.get(c['name']) == 'Totle' for x in _talents(c) if 'ENHANCEMENT_ECLIPSE' in (x.get('name') or '')]
    if t and (t[0].get('level') or 0) >= 150:
        out.append(act('Tacular', 'Breeding', 'Breeding: to push it, kill actively with Whale Wallop',
                       'about 2,400 active kills = 1 extra hour on the fence, eggs and spices (idleon.wiki). AFK and candy kills don\'t count', 3, 5, 'save', D_utc()))
    return out


def dead_dna(act, full):                                                   # 10 (a)
    # T208: upgrades.json pet_upgrades (runner 04dfdfe, Toolbox calcCellCost, 0 mismatches vs save). Only creator-sourced order:
    # Pulse 2026-10 "faster shinies is priority one" = Grand Martial of Shinytown first. Other rows = cost list only, never ranked.
    u = _res('upgrades')
    if 'pet_upgrades' not in u['systems']:
        raise KeyError('pet_upgrades not in upgrades.json yet (runner adds it from the next daily run)')
    s = u['systems']['pet_upgrades']; dna = float(s.get('dead_dna') or 0)
    op = [r for r in (s.get('rows') or []) + (s.get('no_stat_effect') or []) if r['level'] < (r.get('max_level') or 0) and r['name'] != 'No Upgrade Selected']
    gm = next((r for r in op if r['name'].startswith('Grand Martial')), None)
    if gm:
        P = next(p for p in _data().system('breeding')['petUpgrades'] if _nice(p['name']).startswith('Grand Martial'))
        n, spent, L = 0, 0.0, gm['level']
        while L < gm['max_level']:
            c = P['baseMatCost'] * (1 + L) * P['costMatScale'] ** L
            if spent + c > dna: break
            spent += c; L += 1; n += 1
        if not n: return []
        return [act('Tacular', 'Breeding', f"Dead DNA: buy {n} Grand Martial of Shinytown ({_short(round(spent))} DNA)",
                    f"{gm['level']} -> {L} of {gm['max_level']}, faster shiny levels (Pulse: faster shinies are priority one); {_short(round(dna - spent))} DNA left",
                    2, 0, 'upgrades.json:pet_upgrades', u['save_utc'])]
    ok = sorted((r for r in op if r['cost'] and r['cost'] <= dna), key=lambda r: r['cost'])[:3]
    if not ok: return []
    return [act('Tacular', 'Breeding', 'Dead DNA: ' + ', '.join(f"{r['name']} {r['level'] + 1} ({_short(round(r['cost']))})" for r in ok),
                f"Grand Martial maxed; no creator order for the rest, cheapest first; {_short(round(dna))} DNA owned", 3, 0, 'upgrades.json:pet_upgrades', u['save_utc'])]


def dead_dna_source(act, full):                                            # 10 (b)
    # T210: game client N.js (read T209): per trash DNA = floor((randomInt(3,5) + randomFloat() + Holes B_UPG 52 / 100) * (1 + sum C(e) / 4)),
    # C(e) for e in 0, 6, 11, 13 = the four '1.25X GREY DNA FROM TRASHING' Crucible bonuses (save arenaBonuses waves 5/50/125/175; additive, max x2).
    # B_UPG 52 = cavern schematic index 52 (DNA Rock Tumbler) totalBonus. randomInt inclusive of 5 = my read.
    D = _data(); b = D.system('breeding'); eb = D.system('caverns')['engineerBonuses']
    rt = next((e for e in eb if str(e.get('index')) == '52'), None)
    if rt is None: raise KeyError('schematic 52 (DNA Rock Tumbler) not in caverns.engineerBonuses')
    B = float(rt.get('totalBonus') or 0) / 100 if rt.get('unlocked') else 0.0
    cruc = float(b['maxCrucibleLevel'])
    waves = sorted(x['wave'] for x in b['arenaBonuses'] if x['type'] == 'crucible' and 'GREY_DNA' in x['bonus'])
    if len(waves) != 4: raise KeyError(f'expected 4 Crucible Grey DNA bonuses, found {len(waves)}')
    def per(m):
        import math
        v = [math.floor((r + i / 1000 + B) * m) for r in (3, 4, 5) for i in range(1000)]
        return min(v), max(v), sum(v) / len(v)
    have = sum(1 for w in waves if cruc >= w); m = 1 + have / 4
    lo, hi, avg = per(m)
    dna = float(b['deadCells'])
    P = next(p for p in b['petUpgrades'] if _nice(p['name']).startswith('Grand Martial'))
    L, left = P['level'], dna
    cost = lambda L: P['baseMatCost'] * (1 + L) * P['costMatScale'] ** L
    while L < P['maxLevel'] and cost(L) <= left: left -= cost(L); L += 1
    goal = ''
    if L < P['maxLevel']:
        import math
        need = cost(L) - left
        goal = f"; about {math.ceil(need / avg)} trashes for Grand Martial {L + 1}"
    nxt = next((w for w in waves if cruc < w), None)
    lever = ''
    if nxt is not None:
        nlo, nhi, _ = per(1 + (have + 1) / 4)
        lever = f". Biggest lever: Crucible wave {nxt} (you're at {int(cruc)}) makes it {nlo} to {nhi}" + (' (Crucible opens from Luminous Menagerie)' if cruc == 0 else '')
    return [act('Tacular', 'Breeding', f"Dead DNA: trash every pet you don't keep, {lo} to {hi} DNA each",
                f"game code: Rock Tumbler +{B:g} per trash, Crucible x{m:g}{goal}{lever}", 3, 0, 'save', D_utc())]


def _territory_swaps(act):
    # Spec 10 (c), T206: model/territory.py search = Toolbox territory formula, stored pet swaps, greedy.
    # Score = bar fills per hour summed over territories (my read: Toolbox has no spice/hr). Card floor 0.1% per swap.
    from model import territory as TR
    r = TR.search(); names = json.load(open(Path(__file__).resolve().parent.parent / 'sources' / 'toolbox' / 'monster_names.json'))
    mv = [m for m in r['moves'] if m['gain_pct'] >= 0.1]
    if not mv: return []
    nm = lambda n: names.get(n) or n.replace('_', ' ')
    steps = '; '.join(f"{m['territory']}: {nm(m['out'][0])} ({_short(m['out'][2])}) out, stored {nm(m['in'][0])} ({m['in'][1]} gene, {_short(m['in'][2])}) in" for m in mv)
    gain = sum(m['gain_pct'] for m in mv)
    return [act('Tacular', 'Breeding', f"Breeding: {len(mv)} territory pet swap{'s' if len(mv) > 1 else ''}, about +{gain:.1f}% spice",
                steps + ' (Toolbox forage formula; spice per bar fill is my read)', 3, 1, 'territory.py', r['save'])]


def _talents(o):
    if isinstance(o, dict):
        if 'talentId' in o: yield o
        for v in o.values(): yield from _talents(v)
    elif isinstance(o, list):
        for v in o: yield from _talents(v)


def lab(act, full):                                                        # 12 (souped-up part; chips need the picker)
    p = [x for x in _data().get('account.lab.playersCords') if not x.get('soupedUp')]
    D = _data(); lv = {c['name']: (c.get('skillsInfo', {}).get('laboratory') or {}).get('level') for c in D.characters}
    return [act(full.get(x['playerName'], x['playerName']), 'Lab', f"Lab: {full.get(x['playerName'], x['playerName'])} needs time in the lab",
                f"Lab {lv.get(x['playerName'])}, gets souped up at 75", 3, 0, 'save', D_utc()) for x in p]


def rift(act, full):                                                       # 13
    r = _data().get('account.rift'); i = r['currentRift']
    if i >= len(r['list']): return []
    t = _nice(r['list'][i]['task'])
    if 'CANNOT PROGRESS' in t.upper(): return []
    return [act('Global', 'Rift', f"Rift {i + 1}: {_rift_task(t)}", _rift_progress(t, r.get('currentProgress')), 3, 0, 'save', D_utc())]


def _rift_task(t):
    """Game task text -> plain sentence: drop the '@' line break and the 'YOU'VE ... { SO FAR' counter clause."""
    t = re.split(r"\s*(?:YOU'VE|YOU HAVE|YOUR BEST IS)\b", t.replace('@', ' ').upper(), 1)[0].strip().rstrip('.').strip()
    t = re.sub(r'\s+', ' ', t).lower()
    return t[:1].upper() + t[1:] + '.'


def _rift_progress(t, p):
    """The game's '{' placeholder = Rift[1] (account.rift.currentProgress). Missing = DataMissing, never guessed."""
    if p is None: return "progress DataMissing (not in the save)"
    n = re.search(r'\bON (\d+) CHAR', t.upper())
    if n: return f"{p:,} of {n.group(1)} characters done"
    if 'YOUR BEST IS {' in t.upper(): return f"your best so far: {p:,}"
    if 'YOU HAVE {' in t.upper(): return f"you have {p:,} so far"
    m = re.search(r"YOU'VE (\w+) \{", t.upper())
    return f"{m.group(1).lower() if m else 'done'} {p:,} so far"


def tome(act, full):                                                       # 14
    T = _data().get('account.tome'); pts = T['totalPoints']; up = sorted(t for t in T['tops'] if t and t > pts)
    u = _res('upgrades'); L = u['systems']['tome'].get('tome_lines') or []
    near = []
    for r in L:
        q, nq = r.get('qty'), r.get('next_step_qty')
        if isinstance(q, (int, float)) and isinstance(nq, (int, float)) and nq > q > 0 and not r.get('lower_is_better'): near.append((q / nq, r, q, nq))
    near.sort(key=lambda x: -x[0])
    items = [f"{_nice(r['name'])}: {_short(q)} of {_short(nq)}" for _, r, q, nq in near[:5]]
    try:                                                                   # queue 93 (g): pace + days to next bracket
        import ready; pace = ready.tome_pace(_data())
    except Exception as e: pace = f"pace not readable ({e})"
    why = 'closest to their next step' if items else 'next steps not readable this pull'
    return [act('Global', 'Tome', f"Tome: {pts:,.0f} points" + (f", {up[0] - pts:,.0f} to the next bracket" if up else ''),
                (pace + '; ' if pace else '') + why, 3, 9, 'upgrades.json:tome', u['save_utc'], items=items)]


def opals(act, full):                                                      # 20
    d = _res('opal'); r = [x for x in d['optimizer']['rows'] if x['optimized'] > x['current']]
    if not r: return []
    r.sort(key=lambda x: x['current'] - x['optimized']); nm = {v['idx']: v['name'] for v in d['overview'].get('villagers') or d['villagers']}
    b = r[0]
    return [act('Global', 'The Hole', f"The Hole: next 10 opals go to {nm[b['idx']]}", f"has {b['current']}, corgan's best split is {b['optimized']}", 2, 1, 'opal.json', d['save_utc'])]


def monuments(act, full):                                                  # 20
    d = _res('monument'); out = []
    for m in d['characters'][0]['monuments']:
        c = m['charge']
        if c['seconds'] >= c['maxLinear']:
            out.append(act('Global', 'The Hole', f"The Hole: fight the {m['name']} monument", f"its bonus has peaked ({c['multi']:.0f}x)", 0, 2, 'monument.json', d['save_utc']))
    return out


def beanstalk(act, full):                                                  # 25
    u = _res('upgrades'); tiers = [10_000, 100_000, 1_000_000]; items = []
    for r in u['systems']['beanstalk']['rows']:
        left = tiers[r['level']:]
        items.append(f"{_nice(r['name'])} ({r['effect']}): " + ' + '.join(_short(x) for x in left) + (f" = {_short(sum(left))}" if len(left) > 1 else ''))
    return [act('Global', 'Beanstalk', f"Beanstalk: {len(items)} golden foods still need deposits", 'amount left for each tier', 3, 0, 'upgrades.json:beanstalk', u['save_utc'], items=items)] if items else []


def emperor(act, full):                                                    # 26
    s = _res('upgrades'); e = s['systems']['emperor']; n, m = e.get('attempts') or 0, e.get('max_attempts')
    return [act('Cat', 'Emperor', f"Emperor: {n} of {m} fights banked", 'at the cap, new ones are lost' if m and n >= m else '', 0 if m and n >= m else 2, -1, 'upgrades.json:emperor', s['save_utc'])]


def button(act, full):                                                     # 28
    b = _data().get('account.button'); t = b['currentTask']; ds = {x['pressNumber']: x['description'] for x in b['taskSequence']}
    return [act('Global', 'The Button', f"The Button: {_nice(ds.get(t['pressNumber'], 'current task'))}",
                'done, go press it' if t.get('isReady') else f"you have {_short(t['progress'])}", 0 if t.get('isReady') else 3, 8, 'save', D_utc())]


def menagerie(act, full):                                                  # 30
    m = _data().get('account.menagerie'); vis = [x for x in m['missions'] if x.get('visible')]
    out = []
    ready = [x for x in vis if x.get('canClaim')]
    if ready: out.append(act('Global', 'Menagerie', 'Menagerie: claim ' + ', '.join(_nice(x['name']) for x in ready), 'mission done', 0, 0, 'save', D_utc()))
    o = sorted((x for x in vis if not x.get('canClaim') and x.get('requirement')), key=lambda x: -(x['progress'] / x['requirement']))[:5]
    if o: out.append(act('Global', 'Menagerie', 'Menagerie: closest shell missions', 'closest by percent done, not by time', 3, 1, 'save', D_utc(),
                         items=[f"{_nice(x['name'])}: {_short(x['progress'])} of {_short(x['requirement'])}" for x in o]))
    return out


def worship(act, full):                                                    # 9 (A: Zack T200; built T203)
    """While the Menagerie 'Best Waves' mission needs waves: the totem + character charge with the most waves per charge from corgan's
    tower sim on all 8 totems (3 runs each; gain = the lowest of the 3 runs over the record). No line when the sim beats no record."""
    m = next((x for x in _data().get('account.menagerie')['missions'] if x.get('visible') and not x.get('canClaim')
              and 'Best Waves' in (x.get('description') or '')), None)
    d = _res('worship')
    if not m or not d.get('all_trials'): return []
    need = m['requirement'] - m['progress']; best = None
    for t in d['all_trials']:
        for r in t['rows']:
            g = (r.get('min_wave') or 0) - (r.get('best') or 0)
            if g <= 0 or not r.get('charge') or (r.get('charge_now') or 0) < r['charge']: continue
            k = (g / r['charge'], r['charge_now'] / (r['charge_max'] or 1))   # tie: the charge closest to full
            if not best or k > best[0]: best = (k, t, r, g)
    if not best: return []
    _, t, r, g = best; nick = NICKS().get(r['name'], r['name'])
    return [act('Bish', 'Worship', f"Worship: run {_nice(t['name'])} on {nick}'s charge for about +{g} waves",
                f"most waves per charge of all 8 totems ({r['charge']} charge); Menagerie needs {need} more", 2, 2, 'worship.json:all_trials', d.get('save_utc'))]


def dancing_coral(act, full):                                              # 31
    D = _data(); n = next((x for x in D.get('account.coralReef.dancingCoral') if not x.get('unlocked')), None)
    if not n: return []
    have = next((i.get('amount') for i in D.get('account.storage.list') if i.get('name') == n['coralName']), 0)
    return [act('Global', 'Coral Reef', f"Coral Reef: next Dancing Coral is {_nice(n['description'])}", f"{_short(have)} of {_short(n['cost'])} {_nice(n['coralName'])}", 3, 2, 'save', D_utc())]


def royal(act, full):                                                      # 42: corgan's low-attention plan (A: Zack T200)
    d = _res('royal'); g = (d.get('goals') or {}).get('low-attention') or {}
    if not g.get('available'): return []
    R = _data().get('account.royalGuardian'); names = {o['mapIndex']: o['name'] for o in R['outposts']}
    units = R['outpostStats']['unitNames']; out = []
    def steps(actions):
        by = {}
        for x in actions: by.setdefault(x.get('mapIdx'), []).append(x)
        L = []
        for mi, xs in by.items():
            prof, bits = {}, []
            for x in xs:
                if x['kind'] == 'profession': prof[units[x['type']]] = prof.get(units[x['type']], 0) + 1
                elif x['kind'] == 'connection':
                    e = x.get('endpoint') or {}
                    bits.append(f"connect to {names.get(e.get('id'), 'map ' + str(e.get('id')))}" if e.get('kind') == 'map' else f"connect to resource node {e.get('id')}")
                else: bits.append(_nice(x['kind']))
            L.append(f"{names.get(mi, 'map ' + str(mi))}: " + ', '.join([f"{n} {u}{'s' if n != 1 else ''}" for u, n in prof.items()] + bits))
        return L
    first = [x for x in g['timelineActions'] if x['kind'] == 'layout-change']
    t = sorted({round(x['timeHours'], 1) for x in g['timelineActions'] if x['kind'] in ('check-in', 'collect', 'layout-change')})
    m = g.get('metrics') or {}; now = steps(first[0]['actions']) if first else []
    items = [('Now' if h == 0 else f"{h:g}h later") + ': ' + ('collect' if h else 'set the layout (list below)')
             + (f", change {len(steps(x['actions']))} outposts" if h and (x := next((y for y in first if round(y['timeHours'], 1) == h), None)) else '') for h in t]
    recs = {}
    for x in d.get('outposts') or []:
        n = ((x.get('outpost_points') or {}).get('recommendation') or {}).get('name')
        if n: recs.setdefault(n, []).append(x['mapIdx'])
    if recs:                                                                # planOutpostPointSpending, best collection per point
        top = max(recs, key=lambda k: len(recs[k])); odd = [f"{names.get(m, m)}: {k}" for k, ms in recs.items() if k != top for m in ms]
        items.append(f"Level-up points: put them in {top} at {'every outpost' if not odd else 'every outpost except ' + ', '.join(odd)} (most collection per point)")
    return [act('Tastic', 'Royal Guardian', f"Royal Guardian: corgan's low-attention plan, {m.get('checkIns', len(t))} check-ins a day",
                f"about {_short(m.get('currencyCollected'))} currency over {g['elapsedHours']}h", 3, 0, 'royal.json', d['save_utc'], items=items,
                more=[('Now' if round(x['timeHours'], 1) == 0 else f"{round(x['timeHours'], 1):g}h later") + ', ' + l for x in first for l in steps(x['actions'])], more_title='Every layout change, outpost by outpost')]


def _e(x):
    m, e = f'{float(x):.1e}'.split('e'); return f"{m.rstrip('0').rstrip('.')}e{int(e)}"


def _plan(k):
    p = _data().get(f'account._zack.plans.{k}')
    if 'error' in p: raise ValueError(p['error'][:120])
    return p


def _rows(rows, n=None):
    return [f"{i}. {_nice(r['name'])} {r['from']} -> {r['to']}" for i, r in enumerate(rows[:n], 1)]


def _cut(L, n):
    """Top n on the card, the rest folded."""
    return dict(items=L[:n], **({'more': L[n:], 'more_title': f'{len(L) - n} more buys'} if len(L) > n else {}))


def gaming(act, full):                                                      # 19 (A: Zack T200: bits, next Superbit, palette; no "ready" lines)
    D = _data(); p = _plan('gaming'); g = D.get('account.gaming'); bits, left = float(p['bits']), p['superbits_left']; items = []
    nx = left[0] if left else None
    if nx:
        snail = int(g.get('snailLevel') or 0); dud = nx['name'] == 'Lucky_Snail' and snail <= 25
        items.append(f"Next Superbit: {_nice(nx['name'])}, {_e(nx['cost'])} bits, you have {_e(bits)} ({nx['cost'] / bits:.0f}x short)")
        if dud and len(left) > 1: items.append(f"It does nothing until the snail is past Lv 25 (it's {snail} now), so the first one that helps is {_nice(left[1]['name'])} at {_e(left[1]['cost'])}")
        items.append("Days left can't be read yet: bits only bank when you harvest")
    tree = {x['name']: x['value'] for x in p['breakdown']['tree'] if x.get('name') and 'value' in x}
    flat = [n for n in ('Log Game', 'Lamp', 'Palette 7', 'Meritocracy', 'Sushi Station') if tree.get(n) == 1]
    if flat: items.append('Bits sources giving nothing yet: ' + ', '.join({'Palette 7': 'DJ Musto palette color', 'Log Game': 'Log Game (needs the Pro Log Flipper Superbit)'}.get(n, n) for n in flat))
    pal = [x for x in g['palette'] if isinstance(x, dict)]
    ref = next(x for x in pal if x['index'] == 11); glob = ref['bonus'] / ref.get('blackStarMulti', 1) / (ref['level'] * ref['x4'])
    f = lambda x, L: (L / (L + 25) if x['x5'] == 1 else L) * x['x4']
    sc = []
    for x in pal:
        if not x.get('chance') or not x['level'] or x['index'] == 21: continue
        b0, b1 = x['bonus'], x['bonus'] * f(x, x['level'] + 1) / f(x, x['level'])
        sc.append((((100 + b1) / (100 + b0) - 1) * 100 * x['chance'], x))
    sc.sort(key=lambda z: -z[0]); n = int(g.get('selectedSlots') or 4); run = sc[:n]
    on = [x['name'] for x in pal if x.get('active')]
    items.append(f"Palette, run these {n}: " + ', '.join(_nice(x['name']) for _, x in run) + ' (most bonus gained per plant)')
    items.append('Running now: ' + ', '.join(_nice(x) for x in on))
    star = sorted((x for x in pal if x['level'] and (x.get('blackStars') or 0) < 2), key=lambda x: -(100 + 2 * x['bonus']) / (100 + x['bonus']))[:3]
    items.append('Best Black Star picks: ' + ', '.join(_nice(x['name']) for x in star))
    miss = sorted((x for x in pal if not x['level'] and x.get('chance')), key=lambda x: -x['chance'])[:3]
    items.append('Missing colors closest to dropping: ' + ', '.join(f"{_nice(x['name'])} (1 in {1 / x['chance']:,.0f} plants)" for x in miss))
    kids = [k for x in g['paletteLuck']['breakdown']['tree'] for k in x.get('children') or [] if k['value'] == 0]
    items.append(f"Palette luck is {g['paletteLuck']['value']:.0f}x. Sources still at 0: " + ', '.join(k['name'] for k in kids))
    return [act('Global', 'Gaming', 'Gaming: bits and palette plan', 'palette order is my read', 3, 1, 'save', D_utc(), items=items)]


def summoning(act, full):                                                   # 24
    p = _plan('summoning'); rows = p['rows']
    if not rows: return []
    b = next((b for r in _data().get('account.summoning.allBattles') for b in r if isinstance(b, dict) and not b.get('won')), None)
    return [act('Cat', 'Summoning', "Summoning: buy these for the next Teal fight" + (f" ({_nice(b['territoryName'])}, win = {_nice(b['bonus']['bonus'])})" if b else ''),
                f"army health {_short(p['health'])} to {_short(p['health_after'])}, damage {_short(p['damage'])} to {_short(p['damage_after'])}, all affordable now", 3, 0, 'save', D_utc(), **_cut(_rows(rows), 6))]


def sushi(act, full):                                                       # 32
    p = _plan('sushi'); rows = p['rows']; free = [x for x in p['no_direct_gain'] if x['affordable']]; lock = sorted(p['research_locked'], key=lambda x: x['need'])[:3]
    if not rows and not free: return []
    items = _rows(rows)
    if free: items.append("Also affordable, they don't raise bucks per hour directly so they can't be ranked: " + ', '.join(_nice(x['name']) for x in sorted(free, key=lambda x: x['cost'])))
    if lock: items.append(f"Locked by Research (you're at {p['research_level']}): " + ', '.join(f"{_nice(x['name'])} at {x['need']}" for x in lock))
    return [act('Global', 'Sushi', 'Sushi: buy these for bucks per hour', f"{(p['after_per_hour'] / p['per_hour'] - 1) * 100:.0f}% more bucks an hour, each pays itself back within 2 days", 3, 1, 'save', D_utc(), items=items)]


TREES = {'grimoire': ('Grimoire', 'extraBones', 'bones'), 'compass': ('Compass', 'dust', 'dust'), 'tesseract': ('Tesseract', 'tachyons', 'tachyons')}


def class_trees(act, full):                                                 # 41: Toolbox's own buy-order walk, damage + the form's own currency from one wallet
    D = _data(); out = []
    for k, (label, cur, word) in TREES.items():
        p = _plan(k); t = p['total_pct']; tot = D.get(f'account.{k}.totalUpgradeLevels')
        if not p['rows']: continue
        L = _rows(p['rows'])
        if k == 'grimoire': nx = (_nice(D.get('account.grimoire.nextUnlock.name')), D.get('account.grimoire.nextUnlock.unlockLevel'))
        elif k == 'tesseract': nx = next(((_nice(u['name']), u['x6']) for u in sorted(D.get('account.tesseract.upgrades'), key=lambda u: u['x6']) if not u['unlocked']), None)
        else: nx = None                                                     # Compass opens path by path, no single total
        kw = _cut(L, 6)
        if nx: kw['items'] = kw['items'] + [f"Next unlock: {nx[0]} at {nx[1]:,} total levels (now {tot:,})"]
        out.append(act(full.get(p['who'], p['who']), label, f"{label}: spend your {word}, {p['steps']} levels",
                       f"+{t.get('damage', 0):.0f}% form damage, +{t.get(cur, 0):.0f}% {word}", 3, 0, 'save', D_utc(), **kw))
    return out


def coins(act, full):                                                       # 43 + 38: Vault and Advice Fish share one coin order
    """Gain = the engine's best stat gain where the upgrade moves a stat (average over the 11), else the rise of the upgrade's own bonus (my read). Order = gain per coin."""
    import math
    D = _data(); V = _res('books')['systems']['vault']; U = {u['index']: u for u in D.get('account.upgradeVault.upgrades')}
    tome = D.get('account.tome.totalPoints'); money = float(D.get('account.currencies.rawMoney')); eng = {}
    for c in V['characters']:
        for st in c['stats']:
            for r in st['ranked_by_gain_per_cost']: eng.setdefault(r['key'], {}).setdefault((st['stat'], st.get('skill')), []).append(r['gain_pct'])
    cand = []
    for r in V['rows']:
        i = int(r['key'].split('_')[1]); u = U[i]; lv = r['level']
        c0 = lambda L, u=u: L + (u['x1'] + L) * u['x2'] ** L
        k = u['cost'] / c0(lv); b = float(u['bonus'])
        own = (lambda L, b=b, lv=lv: math.log((100 + b * (L + 1) / lv) / (100 + b * L / lv)) * 100) if i != 57 else (lambda L, b=b, lv=lv: b / lv / tome * 100)
        if i == 89: own = lambda L: sum(math.log((100 + float(x['bonus']) * (101 + L) / (100 + lv)) / (100 + float(x['bonus']) * (100 + L) / (100 + lv))) * 100 for j, x in U.items() if 61 <= j <= 88 and x['level'] and float(x['bonus']) > 0)
        e = max((sum(v) / 11 for v in eng.get(r['key'], {}).values()), default=0)
        g = own if i == 89 or not e else (lambda L, e=e: e)
        cand.append({'sys': 'Vault', 'name': r['name'], 'lv': lv, 'max': r['max_level'], 'cost': lambda L, k=k, c0=c0: k * c0(L), 'gain': g})
    for u in D.get('account.adviceFish.upgrades'):
        cand.append({'sys': 'Advice Fish', 'name': _nice(u['name']), 'lv': u['level'], 'max': 10 ** 9, 'cost': lambda L, u=u: 1.15 ** L * 10.01 ** u['x3'],
                     'gain': lambda L, u=u: math.log((100 + (L + 1) / (101 + L) * u['x2']) / (100 + L / (100 + L) * u['x2'])) * 100})
    buys, left = [], money
    while len([b for b in buys if b[0] == 'Vault']) < 10 and len(buys) < 400:
        ok = [c for c in cand if c['lv'] < c['max'] and c['cost'](c['lv']) <= left]
        if not ok: break
        c = max(ok, key=lambda c: c['gain'](c['lv']) / c['cost'](c['lv'])); left -= c['cost'](c['lv']); c['lv'] += 1; buys.append((c['sys'], c['name'], c['lv']))
    vb = [b for b in buys if b[0] == 'Vault']; fb = {}
    for s, n, L in buys:
        if s == 'Advice Fish': a = fb.setdefault(n, [L - 1, L]); a[1] = L
    out = []
    if vb: out.append(act('Global', 'Vault', f"Vault: next {len(vb)} buys in order", f"all 10 plus the Advice Fish buys take {(money - left) / money * 100:.0f}% of your coins; order is my read", 3, 1, 'books.json', D_utc(),
                          items=[f"{i}. {n} to {L}" for i, (_, n, L) in enumerate(vb, 1)]))
    if fb: out.append(act('Global', 'Advice Fish', 'Advice Fish: ' + ', '.join(f"{n} {a} -> {b}" for n, (a, b) in fb.items()), 'cheaper per gain than the next Vault buys', 3, 1, 'save', D_utc()))
    return out


def achievements(act, full):                                               # 48 (list only; "easiest" has no data source yet)
    return []


_UTC = None


def cooking(act, full):                                                    # 11: corgan's 30-day meal plan (speed, owned ladles, NMLB floor) + mastery
    d = _res('cooking'); L = d['ladle']; p = L['plan']; nf = L['nmlb_floor']; m = d['mastery']
    names = {i: _nice(x.get('name')) for i, x in enumerate(_data().system('cooking')['meals'])}
    nm = sum(x['nmlbLevels'] for x in p['perMeal']); other = sum(x['ladleLevels'] + x['jellyLevels'] for x in p['perMeal'])
    tail = (f"next {p['days']} days: +{nm} meal levels from No Meal Left Behind, +{other} from kitchens/ladles/jelly"
            + ("; corgan finds nothing worth buying" if not p['purchases'] else f"; {len(p['purchases'])} buys in plan"))
    out, U = [], d['save_utc']
    rot = (nf.get('rotation') or [None])[0]
    if rot and nf.get('currentPick') != rot['meal']:
        out.append(act('Global', 'Cooking', f"Cooking: set No Meal Left Behind to {rot['name']} ({rot['from']} to {rot['to']})",
                       f"corgan floor rotation day 1; {tail}", 2, 0, 'cooking.json', U))
        tail = ''
    ph = p['timeline'][0]['phases'][0]
    if ph['kind'] == 'now' and ph['ladles'] > 0:
        sv = ph['saving']; lb = ph['levelsBought']
        got = f"+{lb} levels" if lb else f"{sv['progress'] * 100:.0f}% of the way to Lv {sv['toLevel']}"
        out.append(act('Global', 'Cooking', f"Cooking: spend all {_short(ph['ladles'])} ladles on {names.get(sv['meal'], sv['meal'])}",
                       f"corgan plan: {got}" + (f"; {tail}" if tail else ''), 2, 1, 'cooking.json', U))
    o = m.get('optimal') or {}; cur = m.get('currentRate') or 0
    ch = [x for x in o.get('levels') or [] if x['optimal'] != x['current']]
    if ch and cur and o.get('rate', 0) >= cur * (1 + 5 / 100):                    # 5% worth-it bar
        out.append(act('Global', 'Cooking', "Cooking mastery: set " + ', '.join(f"{x['upgrade'].split(' ')[0].title()} {x['current']} to {x['optimal']}" for x in ch),
                       f"corgan optimal points: {_short(cur)} to {_short(o['rate'])} mastery/hr (+{(o['rate'] / cur - 1) * 100:.0f}%)", 2, 2, 'cooking.json', U))
    return out


RES_NAME = {'sailingGold': 'gold'}


def blessings(act, full):
    """16/17 (A: Zack T213): every unmaxed blessing = one spend line on Bish; joins the bits / gold / particles / coins orders."""
    D = _data(); out = []
    for d in D.system('divinity')['deities']:
        c = d.get('cost') or {}; cost, typ = c.get('nextLevelCost') or c.get('cost'), c.get('type')
        if d['level'] >= d['maxLevel'] or not cost or not typ: continue
        hv = c.get('currency')
        if isinstance(hv, dict): hv = hv.get('value') or hv.get('amount') or hv.get('totalAmount')
        b = d.get('blessingBonus') or 0
        res = RES_NAME.get(typ, typ); st = _nice(str(d.get('blessing', '')).replace('{', f"{b:,.0f}"))
        gain = 100 * (b / max(1, d['level'])) / (100 + b) if 'Divinity PTS' in st else 0
        out.append(act('Bish', 'Divinity', f"Divinity: level {d.get('name')} blessing {d['level']} -> {d['level'] + 1}",
                       f"now {st}; costs {_short(cost)} {res}, you have {_short(hv)}", 2, 0, 'save', D_utc(),
                       spend={'res': res, 'cost': cost, 'have': hv, 'gain': gain, 'n': 0}))
    return out


def divinity_points(act, full):
    """16/17 (A: Zack T213): corgan's spiral reserve first; God Rank + Coral Kid buys then go through the spend step
    on the points above it. God Rank = Toolbox's game rank (raw Divinity rank minus 10)."""
    d = _res('coralkid')
    if not d.get('unlocked'): return []
    rs = d.get('reserve') or {}; kept = (rs.get('points') or 0) if rs.get('available') else 0
    have, out, U = max(0, (d.get('points') or 0) - kept), [], d['save_utc']
    rank = _data().system('divinity')['godRank']
    offers = (d.get('offering_plan') or {}).get('offers') or []
    tr, sure = next((o for o in offers if o.get('recommended')), None), next((o for o in offers if o.get('chance', 0) >= 1), None)
    ru = next((u for u in d.get('upgrades') or [] if u.get('id') == 'rank'), d.get('rank_up') or {})
    if tr:
        g = max(ru.get('claim_point_gain_pct') or 0, ru.get('claim_exp_gain_pct') or 0, ru.get('class_factor_gain_pct') or 0)
        out.append(act('Bish', 'God Rank', f"God Rank: make offering {tr['slot'] + 1} for rank {rank + 1}, {_short(tr['cost'])} points a try at {tr['chance'] * 100:.0f}%",
                       (f"a sure rank costs {_short(sure['cost'])}; " if sure else '') + f"you have {_short(have)} above corgan's spiral reserve ({_short(kept)} kept)"
                       + (f"; rank up = +{g:.1f}% class factor" if g else ''), 2, 0, 'coralkid.json', U,
                       spend={'res': 'Divinity points', 'cost': tr['cost'], 'have': have, 'gain': g, 'n': 0}))
    for u in d.get('upgrades') or []:
        if u.get('id') == 'rank' or not (u.get('unlocked') and u.get('safe') and u.get('currency') == 'points' and u.get('cost')): continue
        g = max(u.get('claim_point_gain_pct') or 0, u.get('claim_exp_gain_pct') or 0, u.get('class_factor_gain_pct') or 0)
        if g <= 0: continue
        out.append(act('Bish', 'Coral Kid', f"Coral Kid: buy {u['name']} {u['level']} -> {u['level'] + 1}",
                       f"+{g:.1f}% claim; costs {_short(u['cost'])} points, you have {_short(have)} above the spiral reserve", 3, 0, 'coralkid.json', U,
                       spend={'res': 'Divinity points', 'cost': u['cost'], 'have': have, 'gain': g, 'n': 0}))
    return out


def spend_step(acts):
    """16/17 shared spending (A: Zack T213 "Approve"). Per resource: (1) main-goal chain lines, (2) most tracked stats,
    (3) gain per cost. Balance walked down that order; a line shows only if it still fits. Nothing shown for what doesn't fit."""
    def num(x):
        try: return float(x)
        except (TypeError, ValueError): return None
    by = {}
    for a in acts:
        s = a.get('spend')
        if s: s['cost'], s['have'] = num(s.get('cost')), num(s.get('have'))
        if s and isinstance(s.get('cost'), (int, float)) and s['cost'] > 0 and isinstance(s.get('have'), (int, float)):
            by.setdefault(s['res'], []).append(a)
    drop = set()
    for res, L in by.items():
        L.sort(key=lambda a: (not a.get('chain'), -(a['spend'].get('n') or 0), -(a['spend'].get('gain') or 0) / a['spend']['cost']))
        left = min(a['spend']['have'] for a in L)
        for i, a in enumerate(L):
            if a['spend']['cost'] <= left: left -= a['spend']['cost']; a['spend']['order'] = i
            else: drop.add(id(a))
    return [a for a in acts if id(a) not in drop]


def D_utc():
    global _UTC
    if _UTC is None:
        from brain import latest_save
        _UTC = latest_save()[1]
    return _UTC


LINES = [library, lab_chips, lab_shop, super_talents, refinery, death_note, prayers, armor, breeding, dead_dna, dead_dna_source, lab, rift, tome, opals, monuments, beanstalk, emperor,
         button, menagerie, worship, dancing_coral, royal, gaming, summoning, sushi, class_trees, coins, cooking, blessings, divinity_points]


def group_global(actions):
    """49: one line per system on Global. Order kept from the brain; a system with several lines becomes one entry with a list."""
    by, order = {}, []
    for a in actions:
        if a['system'] not in by: by[a['system']] = []; order.append(a['system'])
        by[a['system']].append(a)
    out = []
    for s in order:
        L = by[s]
        if len(L) == 1: out.append(L[0]); continue
        strip = lambda t: (t[len(s) + 1:].strip() if t.startswith(s + ':') else t)
        items = []
        for a in L:
            t = strip(a['text']); items.append((t[:1].upper() + t[1:] + (f" ({a['why']})" if a.get('why') else '')))
            items += ['  ' + i for i in a.get('items') or []]
        out.append(dict(L[0], text=f"{s}: {len(L)} things to do", why='', items=items))
    return out


def good_until(parks, full):
    """50: a park ends with the time its target finishes. Today's readable target = an eclipse on that map."""
    d, afk = _res('deathnote'), _res('afk')
    left = {r['map_idx']: r for w in d['worlds'] for r in w['rows'] if not r['eclipsed']}
    for c in afk['characters']:
        p = parks.get(full.get(c['name'], c['name']))
        if not p: continue
        m = next((m for m in c['maps'] if p['text'].endswith(f"W{m['world']} {m['map']}")), None)
        r = left.get(m['mapIdx']) if m else None
        p['good_until'] = (f"good until {r['name']} is eclipsed, about {_hrs(r['kills_to_eclipse'] / (m['kill_credit'] / m['claim_hours']))}"
                           if r and m.get('kill_credit') else 'nothing finishes here, stay parked')


def build(acts, act, full):
    """-> (acts after retire + new lines, missing list). One crashed section never takes down the rest."""
    out, missing = retire(acts), []
    for f in LINES:
        try: out += f(act, full)
        except Exception as e: missing.append(f"ERROR spec {f.__name__}: {type(e).__name__} {e}")
    return out, missing + [f"spec {t}" for t in TODO]
