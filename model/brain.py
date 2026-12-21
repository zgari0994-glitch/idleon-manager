"""Layer 2 brain (queue item 60, A: Zack T103 "Go", PLAN 5.8 / 6). v1 built Thread 105.

Reads results files (results/corgan/*.json) + owners/roster (PLAN 7.6) + brain/goals.yaml + model/priority.json and
outputs, per character, ONLY actions to take before parking, ordered in code. No Claude-picked cross-stat weights.

Order (draft tiering, my read, approved as the queue text):
  tier 0  timers ready / caps full
  tier 1  active-goal blockers (brain/goals.yaml, active: true only; goals 7.3/7.4)
  tier 2  free affordable wins (affordable now AND the system's own engine says it moves a stat)
  tier 3  each system's own rank (optimizer-planned steps)
  Inside a tier: systems on the main-goal need list first (model/priority.json score, code), then the system's own rank.
Exclusive resources: one currency pool per system; rows that top any stat are taken best-first and the pool is
  reduced by each cost when the owned amount is known, so the same coins are never spent twice. No blended score.
AFK park: from results/corgan/afk.json. Never class EXP (A: Zack T105): most credited kills among maps with full
  survivability, tied to the main-goal chain's kill step when it has one (T120).
Chain (60b hookup, T120): main goal + what gates / feeds / boosts it (brain/needs_graph.yaml, 2 steps up), with
  lever how-to (brain/levers_howto.yaml) and open levers (levers.json when present). A system that feeds a bigger
  need takes that need's score (my read), tagged on the line.
  Switch time = the sim's claim window (hours until the AFK claim fills).
Adapters done in v1: upgrades.json (34 systems), afk.json, equinox/emperor/islands timers; T121: spelunk.json, refinery.json; T122: cogs.json, jelly.json; T123 research/sneak/killroy; T124 cooking/farming/sailing/vman; T125 royal/dropdmg/fountain/jar; T126 statues/clamworks/cglunko/opal/monument/glimbo; T127 prisma/minehead/fishing/coinmulti/pickle. Remaining result files are
  listed in ADAPTERS_TODO and named on the output so nothing is silently skipped.

Output: plans/brain.json + plans/brain.md.  `python3 model/brain.py Zemo` = that character only (stdout).
"""
import json, sys
from datetime import datetime, timezone
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
RES = ROOT / 'results' / 'corgan'

ORDER = ['Zemo', 'Cat', 'Ticles', 'Tastic', 'Bish', 'Tacular', 'Totle', 'Matic', 'Naut', 'Topher', 'Tachio']   # PLAN 5.8
sys.path.insert(0, str(ROOT / 'model'))
sys.path.insert(1, str(ROOT))   # T154 queue 67: trapplan does 'from model import data'
try:
    import score as _S; FULL = dict(_S.NICK)                    # full name -> nickname, same table the cards use
except Exception:
    FULL = {}
# Owners (PLAN 7.6, A: Zack). Account-wide systems not listed here go to Global (anyone can do them).
OWNER = {'bubbles': 'Cat', 'vials': 'Cat', 'sigils': 'Cat', 'tesseract': 'Cat',
         'compass': 'Tacular', 'breeding': 'Tacular',
         'grimoire': 'Zemo', 'emperor': 'Cat'}   # Emperor Zemo -> Cat, A: Zack T105
NICE = {'stamps': 'Stamps', 'bubbles': 'Bubbles', 'vials': 'Vials', 'post_office': 'Post Office', 'prayers': 'Prayers',
        'star_signs': 'Star Signs', 'arcade': 'Arcade', 'salt_lick': 'Salt Lick', 'sigils': 'Sigils',
        'atom_collider': 'Atom Collider', 'anvil': 'Anvil', 'forge': 'Forge', 'bribes': 'Bribes', 'hat_rack': 'Hat Rack',
        'cape_vine': 'Cape Vine', 'tome': 'Tome', 'gallery': 'Gallery', 'menagerie': 'Menagerie',
        'zenith_market': 'Zenith Market', 'legend_talents': 'Legend Talents', 'equinox': 'Equinox',
        'beanstalk': 'Beanstalk', 'emperor': 'Emperor', 'gaming': 'Gaming', 'summoning': 'Summoning',
        'summoning_battles': 'Summoning battles', 'islands': 'Islands', 'owl': 'Owl', 'kangaroo': 'Kangaroo',
        'bubba': 'Bubba', 'tesseract': 'Tesseract', 'grimoire': 'Grimoire', 'breeding': 'Breeding', 'compass': 'Compass'}
STAT = {'credited-kills-per-hour': 'kills', 'drop-rate': 'drop rate', 'class-exp-per-hour': 'class EXP',
        'monster-exp': 'monster EXP', 'coin-multi': 'coins', 'crit-damage': 'crit damage', 'multikill-total': 'multikill',
        'skill-exp': 'EXP', 'skill-efficiency': 'efficiency', 'skill-afk': 'AFK gains'}
MIN_GAIN = 0.1   # % : upgrade lines show only when the best gain is at least 0.1% (A: Zack T105)
try:  # queue 103 (T254): name the stat engine's save age instead of a bare 'on demand'
    import se_latest as _se; ADAPTERS_TODO = [_se.line()]
except Exception as _e: ADAPTERS_TODO = [f'statengine (on demand, age unreadable: {_e})']


def short(n):
    try: n = float(n)
    except (TypeError, ValueError): return str(n)
    if abs(n) >= 1e18: return f"{n:.2e}"
    for d, u in ((1e15, 'Q'), (1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if abs(n) >= d: return f"{n / d:.3g}{u}"
    return f"{n:.3g}"


def pct(x):
    return f"+{x:.2g}%" if x < 1 else f"+{x:.3g}%"


def load(name):
    p = RES / f'{name}.json'
    return json.load(open(p)) if p.exists() else None


def age(save_utc, latest_utc):
    try:
        a = datetime.fromisoformat(save_utc.replace('Z', '+00:00')); b = datetime.fromisoformat(latest_utc.replace('Z', '+00:00'))
        return round((b - a).total_seconds() / 3600, 1)
    except Exception: return None


def latest_save():
    snap = (ROOT / 'snapshots' / 'LATEST').read_text().strip()
    d = datetime.strptime(snap, '%Y%m%dT%H%M').replace(tzinfo=timezone.utc)
    return snap, d.isoformat()


def needs():
    """Main-goal need list from model/priority.json (code-computed every pull). section(lower) -> score."""
    try: p = json.load(open(ROOT / 'model' / 'priority.json'))
    except Exception: return {}, None
    return {n['section'].lower(): n.get('score', 0) for n in p.get('needs', [])}, p.get('top')


def active_goals():
    try: g = yaml.safe_load(open(ROOT / 'brain' / 'goals.yaml')) or []
    except Exception: return []
    return [x for x in g if x.get('active')]


# ---------------- needs graph + lever how-to (queue 60b brain hookup, T120) ----------------
# Node names = brain/systems slugs (needs_graph.yaml). Brain systems, priority sections and how-to labels map to them
# by name; ALIAS covers the ones whose names differ. Unmapped = no chain info, never guessed.
ALIAS = {'bubbles': 'alchemy_bubbles', 'alchemy_bubbles': 'alchemy_bubbles', 'vials': 'alchemy_vials',
         'sigils': 'alchemy_p2w', 'spelunking': 'spelunk', 'deathnote': 'death_note', 'salt_lick': 'saltlick',
         'forge': 'forge_upgrades', 'cooking_meals': 'meals', 'coral_kid': 'divinity_coral_kid', 'gem_shop': 'gemshop',
         'vault_summoning': 'vault', 'lab_mainframe': 'lab_bonuses', 'lab': 'lab_bonuses'}
KIND_ORDER = {'gates': 0, 'feeds': 1, 'boosts': 2, 'timing': 3}
CHAIN_DEPTH = 2          # main goal + 2 steps upstream (my read: deeper links are too weak to rank on)
KILL_NODES = {'combat', 'death_note', 'world_progress', 'world_bosses', 'weekly_boss'}


def node(name):
    import re
    k = re.sub(r'[^a-z0-9]+', '_', re.sub(r'^the ', '', str(name).lower().strip())).strip('_')
    return ALIAS.get(k, k)


def graph():
    try: return (yaml.safe_load(open(ROOT / 'brain' / 'needs_graph.yaml')) or {}).get('links') or []
    except Exception: return []


def howto():
    """node -> how-to lines (lever map Part 1)."""
    try: h = (yaml.safe_load(open(ROOT / 'brain' / 'levers_howto.yaml')) or {}).get('systems') or {}
    except Exception: return {}
    out = {}
    for lab, v in h.items():
        for x in (v or {}).get('howto') or []:
            if 'GAP' not in x.get('how', ''): out.setdefault(node(lab), []).append(x)
    return out


def open_levers():
    """node -> count of lever terms with an upgrade row that is not maxed (levers.json, runner). None = file absent."""
    try:
        import levers as _L
        lv = _L.load()
    except Exception:
        return None
    out = {}
    for st in (lv.get('stats') or {}).values():
        for t in (st.get('terms') if isinstance(st, dict) else None) or []:
            u = t.get('upgrade')
            if u and not u.get('maxed'): out[node(t.get('system'))] = out.get(node(t.get('system')), 0) + 1
    return out


def upstream(links, start, depth):
    """Links into `start`, walked `depth` steps up. Each step: link + depth + the node it serves."""
    seen, steps, frontier = {start}, [], [start]
    for d in range(1, depth + 1):
        nxt = []
        for n in frontier:
            for l in sorted((l for l in links if l['to'] == n), key=lambda l: KIND_ORDER.get(l['kind'], 9)):
                steps.append({**l, 'depth': d, 'serves': n, 'my_read': 'my_read' in str(l.get('source'))})
                if l['from'] not in seen: seen.add(l['from']); nxt.append(l['from'])
        frontier = nxt
    return steps


def chain(top, links, how, lev):
    """Main-goal chain: the goal, then whatever gates / feeds / boosts it (needs graph), each with how-to + open levers."""
    if not top: return None
    g = node(top['section'])
    steps = upstream(links, g, CHAIN_DEPTH)
    for s in steps:
        s['howto'] = how.get(s['from'], [])[:2]
        if lev is not None: s['open_levers'] = lev.get(s['from'], 0)
    return {'goal': top['section'], 'node': g, 'score': top.get('score', 0), 'why': top.get('why'),
            'howto': how.get(g, [])[:2], 'open_levers': None if lev is None else lev.get(g, 0), 'steps': steps}


def inherited(need, links):
    """Node -> (score, system it serves, link) : a system that gates / feeds / boosts a need-list system takes that
    system's need score when higher than its own (my read: same mechanism as Vision 1.4, B takes A's target)."""
    out = {}
    for sec, sc in need.items():
        for s in upstream(links, node(sec), CHAIN_DEPTH):
            if s['kind'] == 'timing': continue
            if sc > out.get(s['from'], (0,))[0]: out[s['from']] = (sc, sec, s)
    return out


def act(who, system, text, why, tier, rank, src, save_utc, **kw):
    return {'who': who, 'system': system, 'text': text, 'why': why, 'tier': tier, 'rank': rank, 'src': src,
            'save_utc': save_utc, **kw}


# ---------------- adapters ----------------

def _ranked_lists(stat_entry):
    for k, v in stat_entry.items():
        if k.startswith('ranked') and isinstance(v, list): return v
    return []


def adapt_upgrades(latest_utc):
    u = load('upgrades')
    if not u: return [], ['upgrades']
    out, save = [], u['save_utc']
    for sk, s in u['systems'].items():
        rows = {r['key']: r for r in s.get('rows') or []}
        per_char = bool(s.get('per_character'))
        # every stat's #1 row per character (engine's own rank), then who it helps
        tops = {}   # (row key, char idx or None) -> {'stats': {stat: (gain, char)}, ...}
        for ch in s.get('characters') or []:
            nick = FULL.get(ch.get('name'), ch.get('name'))
            for st in ch.get('stats') or []:
                lst = [x for x in _ranked_lists(st) if (x.get('gain_pct') or 0) >= MIN_GAIN]
                if per_char: lst = [x for x in lst if rows.get(x['key'], {}).get('char') in (None, ch.get('idx'))]
                if not lst: continue
                top = lst[0]
                k = (top['key'], ch.get('idx') if per_char else None)
                t = tops.setdefault(k, {'row': top, 'stats': {}, 'chars': set()})
                lab = STAT.get(st['stat'], st['stat'])
                if st.get('skill'): lab = f"{st['skill']} {lab}"
                g = t['stats'].get(lab)
                if g is None or top['gain_pct'] > g[0]: t['stats'][lab] = (top['gain_pct'], nick)
                t['chars'].add(nick)
        # affordable now only (actions, not targets); exclusive pool per currency
        cand = []
        for (key, cidx), t in tops.items():
            r = rows.get(key, {})
            ok = r.get('affordable', r.get('has_money'))
            if not ok: continue
            cost = r.get('next_cost', r.get('cost'))
            cand.append((-len(t['stats']), cost if isinstance(cost, (int, float)) else 0, key, cidx, t, r))
        pool = {}
        for k in ('particles', 'clusters', 'lumi', 'bits'):
            if isinstance(s.get(k), (int, float)): pool[s.get('currency')] = s[k]
        start = dict(pool)                                             # 16/17: full balance for the shared spend step
        for rank, (_, cost, key, cidx, t, r) in enumerate(sorted(cand, key=lambda c: (c[0], c[1]))):
            cur = r.get('cost_currency') or s.get('currency')
            if cur not in pool and isinstance(s.get('points_left'), (int, float)): pool[cur] = start[cur] = s['points_left']  # T131: 1 point = 1 line
            owned = r.get('owned', pool.get(cur))
            spent = pool.get(cur, owned)
            if isinstance(cost, (int, float)) and cost and isinstance(spent, (int, float)):
                if cost > spent: continue                              # pool already used by a higher row
                pool[cur] = spent - cost
            who = (FULL.get(next((c['name'] for c in s['characters'] if c.get('idx') == cidx), ''), 'Global')
                   if per_char else OWNER.get(sk, 'Global'))
            best = sorted(t['stats'].items(), key=lambda kv: -kv[1][0])[:3]
            gains = ', '.join(f"{pct(g)} {lab}" + ('' if per_char else f" on {c}") for lab, (g, c) in best)
            lvl = f" {r.get('level')} -> {(r.get('level') or 0) + 1}" if isinstance(r.get('level'), int) else ''
            costs = f", costs {short(cost)} {cur}" if cost else ''
            out.append(act(who, NICE.get(sk, sk), f"{NICE.get(sk, sk)}: level {t['row'].get('name', key)}{lvl}",
                           f"{gains}{costs}" + (f", you have {short(owned)}" if isinstance(owned, (int, float)) else ''),
                           2, rank, f'upgrades.json:{sk}', save, key=key, n_stats=len(t['stats']),
                           spend={'res': cur, 'cost': cost, 'have': r.get('owned', start.get(cur)), 'gain': best[0][1][0] if best else 0, 'n': len(t['stats'])}))
        # timers ready / caps full (tier 0)
        if sk == 'equinox' and s.get('bar_full_now'):
            out.append(act('Global', 'Equinox', 'Equinox: bar is full, spend it', 'a full bar stops filling', 0, 0, 'upgrades.json:equinox', save))
        if sk == 'emperor' and (s.get('attempts') or 0) > 0:
            full = s['attempts'] >= (s.get('max_attempts') or 99)
            out.append(act(OWNER['emperor'], 'Emperor', f"Emperor: fight {s['attempts']} Showdown attempts",
                           f"{s['attempts']} of {s.get('max_attempts')} banked" + (', at cap, new ones are wasted' if full else ''),
                           0 if full else 2, -1, 'upgrades.json:emperor', save))
        if sk == 'islands' and s.get('crystal_unclaimed_days') and s.get('crystal_unclaimed_days') >= (s.get('crystal_max_days') or 99):
            out.append(act('Global', 'Islands', 'Islands: claim Crystal Island', f"{s['crystal_unclaimed_days']} of {s['crystal_max_days']} days banked, at cap",
                           0, 0, 'upgrades.json:islands', save))
    return out, []


SPELUNK_OWNER = 'Tastic'


def adapt_spelunk(latest_utc):
    """spelunk.json (T121). corgan's own cave compare on saved stamina, his party rule (first 3 by slot), no pick:
    his winner = most new depths past the cave record (his compare metric, checked on 20261206T1857). Party all at full stamina = cap full (tier 0, regen wasted), else tier 3."""
    d = load('spelunk')
    if not d: return [], ['spelunk']
    m = (d.get('modes') or {}).get('saved') or {}
    w = (m.get('compare_caves') or {}).get('winner')
    if not w: return [], ['spelunk']
    chars = (d.get('inputs') or {}).get('characters') or []
    party = [c for c in chars if c['id'] in (m.get('party') or [])]
    names = [FULL.get(c['name'], c['name']) for c in party]
    full = party and all(c['stamina'] >= c['max'] for c in party)
    rows = sorted((r for r in m['compare_caves'].get('rows') or [] if r.get('label') != w.get('label')),
                  key=lambda r: -(r.get('newDepths') or 0))
    alt = rows[0] if rows else None
    why = (f"sim avg depth {w['depth']:.0f} from {w['startDepth']} (record {w.get('recordDepth')}), "
           f"{w.get('newDepths', 0):.0f} new depths, ~{short(w.get('amber'))} amber")
    if alt: why += f"; next: {alt['label']} {alt.get('newDepths', 0):.0f} new depths"
    why += ('; stamina full, regen is wasted' if full else '') + f"; stamina refills in ~{w.get('recoveryHours', 0):.0f}h"
    # A: Zack T131: Spelunking shows only on its owner's card (best Spelunking buffs; Zack: 'probably Tastic').
    # Per-character POW is not in spelunk.json yet, so owner = SPELUNK_OWNER until queue 63 reads it. corgan's sim
    # numbers are for his 3-slot party rule (first 3 slots), not a solo dive (my read: depth/amber will differ).
    return [act(SPELUNK_OWNER, 'Spelunking', f"Spelunking: dive W7 {w['label']}", why,
                0 if full else 3, 0, 'spelunk.json', d['save_utc'], party=names)], []


def adapt_refinery(latest_utc):
    """refinery.json (T121, Global per Zack: refinery flow is a GLOBAL job). Rank-up ready or a stall/fill flag =
    tier 0; over-ranked = tier 3 (drop rank). 'hold' salts are not actions (no info-only lines, PLAN 5.8)."""
    d = load('refinery')
    if not d: return [], ['refinery']
    out = []
    for r in d.get('salts') or []:
        if not r.get('unlocked'): continue
        nm = r['salt'].replace('_', ' ')
        if r.get('rank_up_ready'):
            out.append(act('Global', 'Refinery', f"Refinery: rank up {nm} ({r['rank']} -> {r['rank'] + 1})",
                           f"ready, safe up to rank {r['max_safe_rank']}", 0, r['index'], 'refinery.json', d['save_utc']))
        for f in r.get('flags') or []:
            out.append(act('Global', 'Refinery', f"Refinery: {nm} {f}",
                           f"first mat dry: {r.get('first_dry_mat')} in ~{r.get('hours_until_dry')}h" if r.get('first_dry_mat') else 'flagged by the refinery sim',
                           0, r['index'], 'refinery.json', d['save_utc']))
        if r.get('action') not in (None, 'hold', 'rank up') and not r.get('flags'):
            out.append(act('Global', 'Refinery', f"Refinery: {nm} {r['action']}",
                           f"rank {r['rank']}, safe max {r['max_safe_rank']}", 3, r['index'], 'refinery.json', d['save_utc']))
    return out, []


def adapt_cogs(latest_utc):
    """cogs.json (T122). Global (cog board is account-wide). corgan's goals as he runs them, no pick; the Thread 7
    guard only: a goal under the worth-it bar (model/cogbar.py) is not an action. One board, so goals over the bar each
    get a line and the why says they compete for it (no Claude pick). Tier 3 = optimizer-planned rearrange."""
    d = load('cogs')
    if not d: return [], ['cogs']
    try:
        from cogbar import gain, WORTH_IT_PCT as BAR
    except Exception: return [], ['cogs']
    over = [(g, r, gain(g, r)) for g, r in (d.get('goals') or {}).items() if gain(g, r) >= BAR]
    out = []
    for i, (g, r, gp) in enumerate(sorted(over, key=lambda x: -x[2])):
        c = r.get('change_pct') or {}
        n = len(r.get('moves') or []) + len(r.get('tiny_moves') or [])
        why = (f"corgan best of {d.get('runs')} runs +{gp:.1f}% {g}; build {c.get('build')}%, con exp {c.get('conexp')}%, "
               f"flaggy {c.get('flaggy')}%; {n} moves, list on the cog card")
        if len(over) > 1: why += f"; {len(over)} goals over the {BAR}% bar share one board"
        out.append(act('Global', 'Cogs', f"Cogs: rearrange the board for {g} ({n} moves)", why, 3, i, 'cogs.json', d['save_utc']))
    return out, []


def adapt_jelly(latest_utc):
    """jelly.json (T122). Global. corgan's plan order as shipped (objective clear). Bloodcells = one pool: steps in his
    order are bought while the running cost fits what's owned (tier 2, his engine says each moves boss progress);
    the first one that doesn't fit = tier 3 save-for line with his wait. Layout over the bar = tier 3 (his dps objective)."""
    d = load('jelly')
    if not d or d.get('unlocked') is False: return [], ([] if d else ['jelly'])
    try:
        from cogbar import WORTH_IT_PCT as BAR
    except Exception: BAR = 5
    out, have = [], (d.get('progress') or {}).get('bloodcells') or 0
    plan = d.get('plan') or {}
    seq = {x.get('step'): x for x in plan.get('sequence') or []}
    spent = 0
    for s in d.get('next_steps') or []:
        c = s.get('cost') or 0
        if spent + c <= have:
            spent += c
            out.append(act('Global', 'Jelly', f"Jelly: buy {s['name']} ({short(c)} bloodcells)",
                           f"corgan step {s['step']} for boss {d.get('boss')}; {short(have - spent)} bloodcells left after",
                           2, s['step'], 'jelly.json', d['save_utc']))
            continue
        w = (seq.get(s['step']) or {}).get('waitDays')
        out.append(act('Global', 'Jelly', f"Jelly: save for {s['name']} ({short(c)} bloodcells)",
                       f"corgan step {s['step']}; {short(have - spent)} free now" + (f", ~{w:.1f} days of his projected wait" if w else '')
                       + (f"; boss {d.get('boss')} clear ~{plan['projectedClearDays']:.0f} days out" if plan.get('projectedClearDays') else ''),
                       3, s['step'], 'jelly.json', d['save_utc']))
        break
    L = d.get('layout_plan') or {}
    if (L.get('gain_pct') or 0) >= BAR and L.get('moves'):
        out.append(act('Global', 'Jelly', f"Jelly: re-lay the board ({len(L['moves'])} moves)",
                       f"corgan dps layout +{L['gain_pct']}%", 3, 99, 'jelly.json', d['save_utc']))
    return out, []


def adapt_research(latest_utc):
    """research.json (T123). Global (Research is in the scope GLOBAL table). corgan as shipped (tournament off).
    Grid points his sim can spend = tier 2 (free gain, nothing traded); shape/lens moves = tier 3, shown only when his
    exp/hr gain clears the Thread 7 worth-it bar (cogbar). free_points (can't raise EXP) are not an action."""
    d = load('research')
    if not d or d.get('unlocked') is False: return [], ([] if d else ['research'])
    try:
        from cogbar import WORTH_IT_PCT as BAR
    except Exception: BAR = 5
    out, g = [], d.get('gain_pct') or 0
    lv = f"level {d.get('research_level')}, {short(d.get('exp_hr_now'))} -> {short(d.get('exp_hr_opt'))} exp/hr"
    if d.get('grid_points_to_spend') and d.get('grid_steps'):
        out.append(act('Global', 'Research', f"Research: spend {d['grid_points_to_spend']} grid points ({len(d['grid_steps'])} steps)",
                       f"corgan grid order; {lv}", 2, 0, 'research.json', d['save_utc']))
    moves = len(d.get('shape_moves') or []) + len(d.get('lens_moves') or [])
    if moves and g >= BAR:
        up = next((e for e in d.get('later_events') or [] if e.get('event') == 'level-up'), None)
        why = f"corgan +{g:.1f}% research exp/hr; {lv}" + (f"; next level in ~{up['hour']:.1f}h" if up else '')
        out.append(act('Global', 'Research', f"Research: move {moves} shapes/lenses", why, 3, 1, 'research.json', d['save_utc']))
    return out, []


def adapt_sneak(latest_utc):
    """sneak.json (T123). Global (Sneaking is in the scope GLOBAL table). corgan goal jade as shipped.
    Floor moves = tier 2 (a twin off a floor earns nothing, his best puts it on one). Gear moves only when his sim
    proved the gain (proven + gain_pct): on 20261206T1857 saved jade/hr reads 0 so the swap is unproven, no line
    (PLAN status: Zack checks in game)."""
    d = load('sneak')
    if not d: return [], ['sneak']
    out = []
    for i, m in enumerate(d.get('floor_moves') or []):
        t = m['twin'] + 1
        why = (f"corgan best ({d.get('winner_label')}): twin {t} is "
               + ('on no floor, earns nothing' if not m['from'] else f"on floor {m['from']}"))
        out.append(act('Global', 'Sneaking', f"Sneaking: move ninja twin {t} to floor {m['to']}", why, 2, i,
                       'sneak.json', d['save_utc']))
    gm, gp = d.get('gear_moves') or [], d.get('gain_pct')
    if gm and d.get('proven') and gp:
        out.append(act('Global', 'Sneaking', f"Sneaking: gear swap ({len(gm)} changes)",
                       f"corgan +{gp:.0f}% {d.get('goal')}/hr, proven", 3, 50, 'sneak.json', d['save_utc']))
    return out, []


def adapt_killroy(latest_utc):
    """killroy.json (T123). corgan baseline this week, no pick (Layer 2). Nothing eligible / all used = no line.
    A non-empty run is not parsed yet (shape unseen on a real save): listed as missing so it is never silently skipped."""
    d = load('killroy')
    if not d: return [], ['killroy']
    out = []
    used = {(e['slot'], e['map']) for c in (d.get('this_week') or {}).get('characters', []) for e in c['encounters'] if e.get('used')}
    groups = {}
    for r in d.get('results') or []:
        if r.get('complete') and (r['slot'], r['map']) not in used: groups.setdefault((r['slot'], r['map']), []).append(r)
    for (slot, mp), rs in groups.items():   # sweep T262: best sim kills per encounter = argmax of corgan's sim, no weights
        rs.sort(key=lambda r: -(r.get('mean') or {}).get('kills', 0)); b = rs[0]; m = b.get('mean') or {}
        who = FULL.get(b['name'], b['name']); w = b['mapIdx'] // 50 + 1
        nxt = f"; next best {FULL.get(rs[1]['name'], rs[1]['name'])} {short(rs[1]['mean']['kills'])}" if len(rs) > 1 else ''
        out.append(act(who, 'Killroy', f"Killroy: run W{w} {mp} this week ({b['family']} slot)",
                       f"sim ~{short(m.get('kills', 0))} kills, ~{m.get('skullsPicked', 0):.0f} skulls (best of {len(rs)} eligible{nxt})",
                       2, 0, 'killroy.json', d['save_utc']))
    return out, []


def _bar():
    try:
        from cogbar import WORTH_IT_PCT as BAR
    except Exception: BAR = 5
    return BAR


def adapt_cooking(latest_utc):
    """cooking.json (T124). Global (Cooking is in the scope GLOBAL table). corgan as shipped (speed, ranks forecast).
    NMLB meal off his floor rotation = tier 2 (free). Unspent mastery points with his optimal levels = tier 2.
    Kitchen forecast = tier 3 only when proven and over the worth-it bar. Yellow meal points: 14 goals, no default
    pick in his code and Claude picks no goals (PLAN 2.5), so not a line until Zack names the goal (listed missing)."""
    d = load('cooking')
    if not d: return [], ['cooking']
    out, L = [], d.get('ladle') or {}
    f = L.get('nmlb_floor') or {}
    rot = (f.get('rotation') or [None])[0]
    if rot and f.get('currentPick') is not None and f['currentPick'] != rot['meal']:
        out.append(act('Global', 'Cooking', f"Cooking: set No Meal Left Behind to {rot['name']}",
                       f"corgan floor rotation day 1 ({rot['from']} -> {rot['to']}), {short(rot['ladlesSaved'])} ladles saved",
                       2, 0, 'cooking.json', d['save_utc']))
    m = d.get('mastery') or {}
    if m.get('pointsAvailable'):
        ups = [x for x in (m.get('optimal') or {}).get('levels') or [] if x['optimal'] > x['current']]
        if ups:
            out.append(act('Global', 'Cooking', f"Cooking: spend {m['pointsAvailable']} mastery points ("
                           + ', '.join(f"{x['upgrade'].split(' ')[0].title()} +{x['optimal'] - x['current']}" for x in ups) + ')',
                           f"corgan optimal, {short(m.get('currentRate'))} -> {short(m['optimal'].get('rate'))} mastery/hr",
                           2, 1, 'cooking.json', d['save_utc']))
    kf = (L.get('kitchen_forecast') or {}).get('result') or {}
    if kf.get('proven') and kf.get('improved') and (kf.get('gain') or 0) * 100 >= _bar():
        out.append(act('Global', 'Cooking', 'Cooking: follow the kitchen forecast plan',
                       f"corgan +{kf['gain'] * 100:.1f}% {kf.get('objective')}, proven", 3, 2, 'cooking.json', d['save_utc']))
    return out, ['cooking yellow points (goal pick = Zack)']


def adapt_farming(latest_utc):
    """farming.json (T124). Global (scope table). corgan objective rankXp as shipped.
    Unspent land rank points spent his way = tier 2. Market path steps (affordable, his order) = tier 2.
    Bean trade only when it sets a new record = tier 2. Exotic buys left with the weekly reset under 24h = tier 0
    (use it or lose it). Plot replant (his assignment) has no gain number vs the current plots, so no line (my read)."""
    d = load('farming')
    if not d: return [], ['farming']
    out, su = [], d['save_utc']
    lr = (d.get('land_rank') or {}).get('plan') or {}
    if lr.get('pointsAvailable') and lr.get('changes'):
        out.append(act('Global', 'Farming', f"Farming: spend {lr['pointsAvailable']} land rank points ("
                       + ', '.join(f"{c['name']} +{c['delta']}" for c in lr['changes']) + ')',
                       f"corgan {lr.get('objective')}: +{(lr.get('relativeGain') or 0) * 100:.1f}% rank XP", 2, 0, 'farming.json', su))
    for mk in d.get('markets') or []:
        seq = (mk.get('path') or {}).get('sequence') or []
        if seq:
            out.append(act('Global', 'Farming', f"Farming: {mk.get('page')} market, buy {len(seq)} upgrades in corgan's order",
                           f"+{(mk['path'].get('relativeGain') or 0) * 100:.1f}% rank XP", 2, 1, 'farming.json', su))
    b = d.get('beans') or {}
    if b.get('newRecord'):
        out.append(act('Global', 'Farming', 'Farming: trade crops for beans', f"new record ({short(b.get('beansAfterTrade'))} beans)",
                       2, 2, 'farming.json', su))
    ex = d.get('exotics') or {}
    left, secs = (ex.get('limits') or {}).get('remaining') or 0, (ex.get('week') or {}).get('secondsRemaining')
    if secs is not None:
        secs -= (age(su, latest_utc) or 0) * 3600
    if left and secs is not None and 0 < secs < 86400:
        n = sum(1 for r in ex.get('rows') or [] if r.get('affordable') and r.get('purchaseAvailable'))
        out.append(act('Global', 'Farming', f"Farming: use {left} exotic market buys before the weekly reset",
                       f"resets in ~{secs / 3600:.0f}h; {n} affordable now", 0, 3, 'farming.json', su))
    return out, []


def adapt_sailing(latest_utc):
    """sailing.json (T124). Global (Sailing is in the scope GLOBAL table). corgan goal artifact, optimized fleet as shipped.
    Fleet reassignment = tier 3 when his fleet beats the current save's fleet by the worth-it bar (artifact finds/hr,
    his goal). Boat upgrades: one pool per currency, each next level bought while the running cost fits the balance,
    cheapest first (count, my read) = tier 2. Full chest pile = tier 0."""
    d = load('sailing')
    if not d: return [], ['sailing']
    out, su = [], d['save_utc']
    pile = (d.get('overview') or {}).get('pile') or {}
    if pile.get('capacity') and (pile.get('current') or 0) >= pile['capacity']:
        out.append(act('Global', 'Sailing', 'Sailing: collect the chest pile (full)', f"{pile['current']}/{pile['capacity']}",
                       0, 0, 'sailing.json', su))
    fo, fc = d.get('fleet') or [], {b['boatIdx']: b for b in d.get('fleet_current_save') or []}
    a_new, a_cur = sum(b.get('artifactFindsPerHour') or 0 for b in fo), sum(b.get('artifactFindsPerHour') or 0 for b in fc.values())
    t_new, t_cur = sum(b.get('treasurePerHour') or 0 for b in fo), sum(b.get('treasurePerHour') or 0 for b in fc.values())
    if a_cur > 0 and (a_new / a_cur - 1) * 100 >= _bar():
        moved = sum(1 for b in fo if b['boatIdx'] in fc and fc[b['boatIdx']]['captainIdx'] != b['captainIdx'])
        isl = sorted({b['islandIdx'] for b in fo})
        out.append(act('Global', 'Sailing', f"Sailing: re-send the fleet (corgan's boat/captain/island plan, {moved} captain swaps)",
                       f"artifact finds x{a_new / a_cur:.1f}, treasure {short(t_cur)} -> {short(t_new)}/hr"
                       + (f", all to island {isl[0]}" if len(isl) == 1 else f", islands {isl}"),
                       3, 1, 'sailing.json', su))
    pools, buys = {}, []
    for x in sorted((x for x in d.get('ship_levels') or [] if x.get('next')), key=lambda x: x['next']['cost']):
        n, cur = x['next'], (x['next'].get('currency') or {}).get('name') or n.get('type')
        spent = pools.get(cur, 0)
        if spent + n['cost'] <= (n.get('balance') or 0):
            pools[cur] = spent + n['cost']; buys.append(x)
    if buys:
        out.append(act('Global', 'Sailing', f"Sailing: buy {len(buys)} boat upgrades (cheapest first)",
                       f"all affordable now across {len(pools)} currencies"
                       + (f" ({short(pools['Gold Bars'])} gold bars)" if 'Gold Bars' in pools else '') + '; loot = more treasure, speed = more trips',
                       2, 2, 'sailing.json', su))
    return out, []


def adapt_vman(latest_utc):
    """vman.json (T124). Void Trial: only eligible characters (Voidwalker / Virtuoso) are simulated; the line goes on that
    character. Tier 3 only when his route beats the character's best score; otherwise no line."""
    d = load('vman')
    if not d: return [], ['vman']
    out = []
    for r in d.get('runs') or []:
        res = r.get('result') or {}
        if (res.get('score') or 0) > (res.get('highestScore') or 0):
            who = FULL.get(r.get('name'), r.get('name'))
            out.append(act(who, 'Void Trial', f"Void Trial: run corgan's route ({len(res.get('route') or [])} steps)",
                           f"sim score {res['score']} vs best {res['highestScore']}", 3, 0, 'vman.json', d['save_utc']))
    return out, []


def adapt_royal(latest_utc):
    """royal.json (T125). Global. corgan's page subgoal as shipped (settings.subgoal, drain-before-reset on 1857); the other
    7 goals are his alternatives, not picked (PLAN 2.5). His timeline's first layout change = tier 3 (no gain number vs the
    current layout in his output, so no worth-it bar). Goal not available / no actions = no line."""
    d = load('royal')
    if not d: return [], ['royal']
    sub = (d.get('settings') or {}).get('subgoal')
    g = (d.get('goals') or {}).get(sub) or {}
    t = [x for x in g.get('timelineActions') or [] if x.get('kind') == 'layout-change' and x.get('actions')]
    if not g.get('available') or not t: return [], []
    m = g.get('metrics') or {}
    first = t[0]
    why = (f"corgan {sub}: {m.get('layoutChanges', len(t))} layout changes over ~{g.get('elapsedHours', 0):.0f}h to the reset, "
           f"{short(m.get('currencyCollected'))} currency, {short(m.get('rankExpPerHour'))} rank exp/hr")
    return [act('Global', 'Royal Guardian', f"Royal Guardian: set corgan's layout ({len(first['actions'])} changes now)",
                why, 3, 0, 'royal.json', d['save_utc'])], []


def adapt_dropdmg(latest_utc):
    """dropdmg.json (T125). Drop rate + damage breakdowns per character (PLAN 4 status: breakdowns). Info only, no
    action in his output, so never a line (card rule 5.8: no info-only lines)."""
    return [], ([] if load('dropdmg') else ['dropdmg'])


def adapt_fountain(latest_utc):
    """fountain.json (T125). Global. corgan goal currency as shipped. His planner/optimizer tabs list only what moves the
    goal and is affordable; his 24h sim buys at time 0 = affordable now = tier 2 (one line, all time-0 buys)."""
    d = load('fountain')
    if not d: return [], ['fountain']
    sim = d.get('simulation') or {}
    now = [e for e in sim.get('events') or [] if e.get('type') == 'buy-upgrade' and (e.get('time') or 0) == 0]
    if not now: return [], []
    a, b = sum((sim.get('startCurrRates') or [0])[:1]), sum((sim.get('endCurrRates') or [0])[:1])
    why = f"corgan 24h sim, {len(now)} affordable now" + (f"; bronze {short(a)} -> {short(b)}/hr over the day" if a and b else '')
    return [act('Global', 'Fountain', 'Fountain: buy ' + ', '.join(f"{e['name']} to {e['newLv']}" for e in now),
                why, 2, 0, 'fountain.json', d['save_utc'])], []


def adapt_jar(latest_utc):
    """jar.json (T125). Global. New jar type affordable = tier 2. corgan's next-tier recommendation = tier 3
    (his pick of which rupie type to push to the next power of 10)."""
    d = load('jar')
    if not d: return [], ['jar']
    out, o = [], d.get('overview') or {}
    if o.get('can_afford_new_jar'):
        out.append(act('Global', 'Jar', f"Jar: buy jar type {o.get('jar_types_owned', 0) + 1} ({short(o.get('new_jar_cost'))} {o.get('new_jar_currency_name')})",
                       f"affordable now, {o.get('jar_types_owned')} of {o.get('total_jar_types')} owned", 2, 0, 'jar.json', d['save_utc']))
    r = d.get('next_tier_recommendation') or {}
    if r.get('name') and r.get('deficit'):
        row = next((x for x in d.get('next_tier') or [] if x.get('name') == r['name']), {})
        why = f"corgan next-tier pick, ~{r.get('hrs_all_slots', 0) * 60:.0f} min on all slots"
        if row.get('nextBonus') is not None: why += f", bonus {short(row.get('curBonus'))} -> {short(row['nextBonus'])}"
        out.append(act('Global', 'Jar', f"Jar: make {r['deficit']} more {r['name']} (to {r.get('next_pow10')})",
                       why, 3, 1, 'jar.json', d['save_utc']))
    return out, []


def adapt_statues(latest_utc):
    """statues.json (T126). corgan statue planner as shipped (target next level for all, sort game) + his farming tab on
    the first accessible map (default). Statue levels are shared (all 11 planner rows equal on 1857); his output has the
    statues needed per statue but not statues owned, so nothing is affordable/actionable from it = info only, no line
    (card rule 5.8). Farming map rates = AFK park input, not a line. Ticles turn-in stays his owner job (PLAN 7.6)."""
    return [], ([] if load('statues') else ['statues'])


def adapt_clamworks(latest_utc):
    """clamworks.json (T126). Global. Upgrades from the saved-best character (highest pearls/hr, queue item 2) in corgan's
    own rank order (pearls-per-kill gain per pearl); buy down his list while the pearl balance covers it = tier 2.
    Promotion affordable = tier 3 (chance roll). Utility upgrades (no pearls-per-kill gain) are not ranked by him: no line."""
    d = load('clamworks')
    if not d: return [], ['clamworks']
    out, bal = [], (d.get('global') or {}).get('pearl_balance') or 0
    bi = (d.get('best') or {}).get('charIdx')
    ch = next((c for c in d.get('characters') or [] if c.get('charIdx') == bi), None)
    buys = []
    for u in sorted((ch or {}).get('upgrade_priority') or [], key=lambda u: u.get('rank', 99)):
        c = u.get('next_cost')
        if c is None or c > bal or not u.get('ppk_gain_pct'): break
        bal -= c; buys.append(u)
    if buys:
        why = (f"corgan rank on {FULL.get(ch['name'], ch['name'])} (best pearls/hr): "
               + ', '.join(f"{u['name'].title()} +{u['ppk_gain_pct']:.0f}% pearls/kill" for u in buys)
               + f"; {short(d['global']['pearl_balance'])} pearls owned")
        out.append(act('Global', 'Clamworks', 'Clamworks: buy ' + ', '.join(f"{u['name'].title()} ({short(u['next_cost'])})" for u in buys),
                       why, 2, 0, 'clamworks.json', d['save_utc']))
    pr = d.get('promotion') or {}
    if pr.get('can_afford'):
        out.append(act('Global', 'Clamworks', f"Clamworks: try promotion ({short(pr.get('next_cost'))} pearls)",
                       f"{(pr.get('next_chance') or 0) * 100:.0f}% chance, ~{pr.get('expected_attempts')} tries expected",
                       3, 1, 'clamworks.json', d['save_utc']))
    return out, []


def adapt_cglunko(latest_utc):
    """cglunko.json (T126). Global. Cove locked on every character (his map check) = no line; his output has no unlock
    path, so no target line is invented. Once open: his top-ranked upgrade (drop-rate efficiency) = tier 3; currency
    balance is not in his output, so no affordable check (my read)."""
    d = load('cglunko')
    if not d: return [], ['cglunko']
    if not any(c.get('can_reach') for c in d.get('cove_access') or []): return [], []
    top = (d.get('upgrade_priority') or [None])[0]
    if not top: return [], []
    name = next((u['name'] for u in d.get('upgrades') or [] if u.get('idx') == top.get('idx')), f"upgrade {top.get('idx')}")
    return [act('Global', 'Cglunko', f"Cove: level {name} ({short(top.get('nextCost'))})",
                f"corgan's top drop-rate pick, +{top.get('drGain', 0):.2g}% Cove drop rate", 3, 0, 'cglunko.json', d['save_utc'])], []


def adapt_opal(latest_utc):
    """opal.json (T126). Global. corgan's Optimize at page defaults (All Villagers total EXP). His reshuffle shows as a
    tier 3 line only when it beats the current spread by the worth-it bar (same bar as cogs); below it = no line."""
    d = load('opal')
    if not d: return [], ['opal']
    o = d.get('optimizer') or {}
    imp = o.get('improvement_pct') or 0
    if imp < _bar(): return [], []
    ch = [r for r in o.get('rows') or [] if r.get('change')]
    return [act('Global', 'Opal', 'Opal: move opals to ' + ', '.join(f"{r['name']} {r['optimized']}" for r in ch),
                f"corgan optimizer +{imp:.1f}% villager EXP/hr ({short(o.get('current_exp_hr'))} -> {short(o.get('optimized_exp_hr'))})",
                3, 0, 'opal.json', d['save_utc'])], []


def adapt_monument(latest_utc):
    """monument.json (T126). corgan's Bravery odds and Justice case advice are in-the-moment helpers for active play
    (his recommendation depends on the case on screen), and the per-character AFK training is a breakdown. Nothing to
    do before parking = no line (card rule 5.8; my read)."""
    return [], ([] if load('monument') else ['monument'])


def adapt_glimbo(latest_utc):
    """glimbo.json (T126). Ticles (W7 minigames, PLAN 7.6). His acquisition run covers the first material only
    (Run until affordable, queue item 9), so only trades with a stock number are judged: trades whose cumulative cost
    fits the stock = tier 2. Other trades have no stock in his output = no line (my read)."""
    d = load('glimbo')
    if not d: return [], ['glimbo']
    tr = {t['index']: t for t in d.get('trades') or []}
    out = []
    for a in d.get('acquisition') or []:
        r = next((x for x in a.get('rows') or [] if not x.get('error')), None)
        t = tr.get((r or {}).get('index'))
        if not r or not t or r.get('shortfall'): continue
        stock = (r.get('stock') or {}).get('total') or 0
        n = sum(1 for x in t.get('rows') or [] if (x.get('cumulative') or 0) <= stock)
        if n:
            out.append(act('Ticles', 'Glimbo', f"Glimbo: trade {t['material_name']} for {t['upgrade_name']} x{n}",
                           f"{short(stock)} owned covers {n} trades (next {short(t.get('next_quote'))})", 2, 0,
                           'glimbo.json', d['save_utc']))
    return out, []


PRISMA_COST = 10      # fragments per Prisma bubble (Griffy 2026-09-21 KHuU392EW-4 [00:25:17] "10 fragments, you get one prisma bubble")
PAGE = {}   # T251: system key -> ranked list shown on that system's site page (layers block 5), never on cards
PRISMA_FIRST = 'Diamond Chef'   # Griffy's first Prisma pick, same video [00:25:40]
PRISMA_STATS = {'damage': 'damage', 'afk-drop': 'drop rate', 'coin-multi': 'coins', 'crit-damage': 'crit damage',
                'skill-exp': 'EXP', 'skill-efficiency': 'efficiency', 'skill-afk': 'AFK gains'}


def adapt_prisma(latest_utc):
    """prisma.json (T127). Cat (alchemy owner, PLAN 7.6). corgan prisma-calc ranks by Bubble order (no pick), so a line
    only when fragments cover one Prisma (10 each, Griffy). Pick: Griffy's first (Diamond Chef) while it is still open;
    else the open bubble that tops the most tracked stats in his changes (same rule as the upgrade adapter, no weights).
    Under 10 fragments = no line (target info lives in the stat engine / lever map)."""
    d = load('prisma')
    if not d: return [], ['prisma']
    frags = d.get('fragments') or 0
    try:  # T251 sweep: live save count, not the weekly run's (prisma.json 12-14 said 4, save 12-20 had 55)
        import data as _DATA; frags = _DATA.load().get('account.alchemy.prismaFragments', allow_empty=True) or 0
    except Exception: pass
    d = dict(d, fragments=frags)
    n = int(frags // PRISMA_COST)
    if n < 1: return [], []
    ready = {r['id']: r for c in d.get('cauldrons') or [] for r in c.get('rows') or [] if r.get('status') == 'ready'}
    first = next((r for r in ready.values() if r.get('name') == PRISMA_FIRST), None)
    if first:
        return [act(OWNER['bubbles'], 'Prisma', f"Prisma: make {first['name']} prismatic",
                    f"Griffy's first Prisma pick; {short(d['fragments'])} fragments = {n} Prisma ({PRISMA_COST} each)",
                    2, 0, 'prisma.json', d['save_utc'])], []
    tops = {}
    for c in d.get('cauldrons') or []:
        for res in c.get('results') or []:
            if res.get('status') != 'done' or res.get('id') not in ready: continue
            for ch in res.get('changes') or []:
                lab = PRISMA_STATS.get(ch['id'].split(':')[0])
                if not lab or (ch.get('percent') or 0) < MIN_GAIN: continue
                if lab in ('EXP', 'efficiency', 'AFK gains'): lab = f"{ch.get('name', '').split(' - ')[0]} {lab}"
                if ch['percent'] > tops.get(lab, (0,))[0]: tops[lab] = (ch['percent'], res['id'])
    by = {}
    for lab, (g, rid) in tops.items(): by.setdefault(rid, []).append((g, lab))
    if not by: return [], []
    ranked = sorted(by.items(), key=lambda kv: (-len(kv[1]), -max(kv[1])[0]))
    flag = {'Laaarrrryyyy': 'fan tier list S', 'Multorange': 'fan tier list tier 1', 'Premigreen': 'fan tier list tier 1'}
    PAGE['alchemy_bubbles'] = [f"Prisma: {frags:.0f} fragments = {n} Prisma ({PRISMA_COST} each); calc run on save {str(d.get('save_utc'))[:10]}. Used Prismas can't be refunded (DigitalTQ, fan site)"] + [
        f"Prisma #{i + 1}: {ready[r]['name']}, tops {len(g)} stats: " + ', '.join(f"+{x:.3g}% {lab}" for x, lab in sorted(g, reverse=True)[:3])
        + (f" ({flag[ready[r]['name']]})" if ready[r]['name'] in flag else '') for i, (r, g) in enumerate(ranked[:5])] + [
        "Prisma, not scored by the calc: Dust / Bones / Tachyon multi bubbles (Pulse 2025-09-09: '100% worth a prisma')"]
    rid, gl = ranked[0]
    gl.sort(reverse=True)
    return [act(OWNER['bubbles'], 'Prisma', f"Prisma: make {ready[rid]['name']} prismatic",
                f"tops {len(gl)} stats in corgan's calc: " + ', '.join(f"{pct(g)} {lab}" for g, lab in gl[:3])
                + f"; {short(d['fragments'])} fragments = {n} Prisma", 2, 0, 'prisma.json', d['save_utc'])], []


def adapt_ribbons(latest_utc):
    """T251 (A: Zack 12-20 "Approve"): meals block = one ribbon reminder line on the Global card + meals ranked on the meals page.
    Order: creator rows first (brain/systems/meals.md stages 'ribbons', skipping meals already at the creator's target), then the upgrade
    engine's ribbons system (+1 rank re-scored through corgan's descriptors): most stats topped, then biggest gain.
    Meals no descriptor reads (cooking speed, breed odds, library points...) can't be ranked by the engine and are listed as such."""
    import layers, data as _DATA
    try: D = _DATA.load()
    except Exception: D = None
    rk = lambda i: int(D.get(f'account.grimoire.ribbons.{28 + i}', allow_empty=True) or 0) if D else None
    names = {}
    try:
        for m in D.get('account.cooking.meals'): names[str(m['name']).replace('_', ' ')] = m['index']
    except Exception: pass
    order, seen = [], set()
    for row in layers.stages_block('meals'):
        for r in row.get('ribbons') or []:
            i = names.get(r['meal']); now = rk(i) if i is not None else None
            if r['meal'] in seen or now is None or (r.get('target') and now >= r['target']): continue
            seen.add(r['meal']); order.append((r['meal'], now, f"{row.get('source')}" + (f", to T{r['target']}" if r.get('target') else '')))
    u = load('upgrades'); s = ((u or {}).get('systems') or {}).get('ribbons')
    miss = [] if s else ['ribbons (upgrade engine: lands with the next daily optimizer run)']
    eng = []
    if s:
        rows = {r['key']: r for r in s.get('rows') or []}
        best, tops = {}, {}
        for c in s.get('characters') or []:
            for st in c.get('stats') or []:
                lab = STAT.get(st['stat'], st['stat']) if not st.get('skill') else f"{st['skill']} {STAT.get(st['stat'], st['stat'])}"
                lst = [x for x in _ranked_lists(st) if (x.get('gain_pct') or 0) >= MIN_GAIN]
                if lst: tops.setdefault(lst[0]['key'], set()).add(lab)
                for x in lst:
                    b = best.setdefault(x['key'], {}); b[lab] = max(b.get(lab, 0), x['gain_pct'])
        for k in sorted(best, key=lambda k: (-len(tops.get(k, ())), -max(best[k].values()))):
            r = rows.get(k) or {}
            if r.get('name') in seen: continue
            g = sorted(best[k].items(), key=lambda kv: -kv[1])[:3]
            eng.append((r.get('name'), r.get('level'), ', '.join(f"+{v:.3g}% {lab}" for lab, v in g)))
    top = order[0] if order else (eng[0][:2] + (eng[0][2],) if eng else None)
    acts = []
    if top:
        acts.append(act('Global', 'Meals', f"Ribbons: put today's shelf ribbons on {top[0]} ({top[1]} -> {top[1] + 1})",
                        f"daily ribbon check; top pick ({top[2]}). Full order on the meals page", 3, 0,
                        'upgrades.json:ribbons' if s else 'meals.md', (u or {}).get('save_utc') or latest_utc))
    PAGE['meals'] = ([f"Ribbon #{i + 1}: {m} (now T{n}), creator pick: {src}" for i, (m, n, src) in enumerate(order)]
                     + [f"Ribbon #{len(order) + i + 1}: {m} (now T{n}): {g}" for i, (m, n, g) in enumerate(eng[:8])]
                     + ([f"Ribbons, not rankable (no stat the engine reads): {len(s.get('no_stat_effect') or [])} meals, e.g. "
                         + ', '.join(x['name'] for x in (s.get('no_stat_effect') or [])[:6])] if s else []))
    return acts, miss


def adapt_minehead(latest_utc):
    """minehead.json (T127). Ticles (W7 minigames, PLAN 7.6). corgan's upgrade path at his default play params (2.6:
    defaults as shipped; his 'optimized' params are a play style, not ours to pick). Every path step is bought with
    currency left >= 0, so the whole path is affordable now = tier 2, grouped by upgrade. Play advice = active, no line."""
    d = load('minehead')
    if not d: return [], ['minehead']
    pa = ((d.get('path') or {}).get('default_params') or {})
    steps = [s for s in pa.get('path') or [] if (s.get('currency_left') or 0) >= 0]
    if not steps: return [], []
    lv = {}
    for s in steps: lv[s['name']] = s['new_level']
    b, f, db = pa.get('baseline') or {}, pa.get('final_result') or {}, d.get('dashboard') or {}
    return [act('Ticles', 'Minehead', 'Minehead: buy ' + ', '.join(f"{k} to {v}" for k, v in lv.items()),
                f"corgan path: avg damage {short(b.get('avgDmg'))} -> {short(f.get('avgDmg'))} vs {db.get('boss')} "
                f"{short(db.get('boss_hp'))} HP, win {(b.get('winRate') or 0) * 100:.1f}% -> {(f.get('winRate') or 0) * 100:.1f}%; "
                f"uses {short(db.get('mine_currency', 0) - steps[-1]['currency_left'])} of {short(db.get('mine_currency'))}",
                2, 0, 'minehead.json', d['save_utc'])], []


def adapt_fishing(latest_utc):
    """fishing.json (T127). Per character. corgan ranks every lure + line combo at his default objective (EXP). A toolkit
    swap only matters on a character that is fishing: his saved_location (the character's saved fishing spot) set = fishing
    (my read). Then his #1 combo vs the equipped one past the worth-it bar = tier 2 (swap is free). Nobody fishing = no line."""
    d = load('fishing')
    if not d: return [], ['fishing']
    out = []
    for c in d.get('characters') or []:
        if not c.get('saved_location'): continue
        rows = (c.get('ranking') or {}).get('rows') or []
        sel = next((r for r in rows if r.get('selected')), None)
        if not rows or not sel or rows[0] is sel or not sel.get('exp'): continue
        gain = (rows[0]['exp'] / sel['exp'] - 1) * 100
        if gain < _bar(): continue
        out.append(act(FULL.get(c['name'], c['name']), 'Fishing', f"Fishing: equip {rows[0]['lure']} + {rows[0]['line']}",
                       f"corgan #1 of {len(rows)} toolkits, +{gain:.0f}% fishing EXP vs your #{sel['rank']}", 2, 0,
                       'fishing.json', d['save_utc']))
    return out, []


def adapt_coinmulti(latest_utc):
    """coinmulti.json (T127). Breakdown only (A: Zack T34: ships like drop rate / damage), corgan has no ranking or pick.
    Nothing to do before parking = no line. Coin levers show through the upgrade engine's coins stat."""
    return [], ([] if load('coinmulti') else ['coinmulti'])


def adapt_pickle(latest_utc):
    """pickle.json (T127). corgan's Max Pickles per miniboss is advice for an active miniboss kill (hold up to max so each
    held pickle counts as a Death Note kill), not a before-parking step, and his page reads no save (DPS = my read
    stand-in). No line (my read). The W2 Bone Joe Pickle daily buy is not in any result file."""
    return [], ([] if load('pickle') else ['pickle'])


def adapt_traps(latest_utc):
    """Trapping plan (queue 65, T137): model/trapplan.py. Every line on Tacular (he sets all 11 characters' traps from the
    W3 tab, A: Zack T132). No collect lines (W3 automation collects, A: Zack T132)."""
    d = load('traps')
    if not d: return [], ['traps']
    try:
        import trapplan   # T154 queue 67: model/ is on sys.path, not the repo root
        p = trapplan.plan(traps=d)
    except Exception as e:
        return [], [f'ERROR trapplan: {e}']
    who = FULL.get('Tacular', 'Tacular')
    out = [act(who, 'Traps', l['text'], l['why'], l['tier'], 0, 'traps.json', d['save_utc']) for l in p['lines']]
    return out, p['missing']


def adapt_deathnote(latest_utc):
    """deathnote.json (T128). Raw rank list, no pick. Mob ranks grow from where characters AFK (park = Layer 2 map pick)
    and miniboss kills from boss timers (bossrespawns.py), so nothing here is a before-parking step = no line (my read).
    Feeds park/boss logic later, not cards directly."""
    return [], ([] if load('deathnote') else ['deathnote'])


def adapt_printer(latest_utc):
    """printer.json (T128). Per character. Sample size caps at 90%. A character below the cap = tier 3 line naming the
    sources sitting at 0 on it (his inactive_sources); no source is picked for him (2.5). Capped = no line. Which samples
    to take is not in his output, so no sample line."""
    d = load('printer')
    if not d: return [], ['printer']
    out = []
    for c in d.get('chars') or []:
        if c.get('capped') or c.get('sample_size_pct') is None: continue
        out.append(act(FULL.get(c['name'], c['name']), 'Printer',
                       f"Printer: raise sample size to the 90% cap (now {c['sample_size_pct']:.1f}%)",
                       f"{-c.get('headroom_pct', 0):.1f} points short; sources at 0 on this character: "
                       + ', '.join(c.get('inactive_sources') or []), 3, 0, 'printer.json', d['save_utc']))
    return out, []


def adapt_coralkid(latest_utc):
    """coralkid.json (T128). Global (not in OWNER). Two lines, both his output, no objective picked (2.5):
    1) his offering_plan offer flagged recommended + affordable = tier 2 (God Rank attempt).
    2) Coral upgrades: safe + affordable out of points above his reserve (reserve = points kept for spirals; my read)
       with any non-zero gain = one tier 3 line, his list order, no ranking added."""
    d = load('coralkid')
    if not d: return [], ['coralkid']
    if not d.get('unlocked'): return [], []
    out = []
    op = d.get('offering_plan') or {}
    rec = next((o for o in op.get('offers') or [] if o.get('recommended') and o.get('affordable')), None)
    if rec:
        ru, est = d.get('rank_up') or {}, op.get('rankEstimate') or {}
        out.append(act('Global', 'God Rank', f"God Rank: make offering slot {rec['slot'] + 1} (tier {rec['tier']}, "
                       f"{short(rec['cost'])} offerings, {rec['chance'] * 100:.0f}% chance)",
                       f"corgan's recommended offer; rank {ru.get('level')} -> {est.get('target')}, ~{est.get('expectedAttempts', 0):.1f} "
                       f"attempts expected; rank up = " + (f"+{ru['claim_point_gain_pct']:.1f}% claim points" if ru.get('claim_point_gain_pct') is not None else "claim point gain not in results"), 2, 0,
                       'coralkid.json', d['save_utc']))
    rs = d.get('reserve') or {}
    left = (d.get('points') or 0) - ((rs.get('points') or 0) if rs.get('available') else 0)
    buys = []
    for u in d.get('upgrades') or []:
        if not (u.get('unlocked') and u.get('safe') and u.get('currency') == 'points' and u.get('cost') is not None): continue
        g = max(u.get('claim_point_gain_pct') or 0, u.get('claim_exp_gain_pct') or 0, u.get('class_factor_gain_pct') or 0)
        if g <= 0 or u['cost'] > left: continue
        left -= u['cost']; buys.append(f"{u['name']} {u['level']}->{u['level'] + 1}")
    if buys:
        out.append(act('Global', 'Coral Kid', 'Coral Kid: buy ' + ', '.join(buys),
                       f"affordable from points above corgan's spiral reserve ({short(rs.get('points'))} kept); each moves claim points/EXP",
                       3, 0, 'coralkid.json', d['save_utc']))
    return out, []


def adapt_worship(latest_utc):
    """worship.json (T128). Bish owns worship (PLAN 7.6). corgan's optimizer at his defaults (character + trial as shipped).
    Line only when his plan's souls/hr beats the current run by the worth-it bar = tier 2. Trial pick = Layer 2, not here."""
    d = load('worship')
    if not d: return [], ['worship']
    o, df = d.get('optimizer') or {}, d.get('defaults') or {}
    now, plan = o.get('soulsPerHourNow'), o.get('soulsPerHourPlan')
    if not (o.get('ok') and now and plan): return [], []
    gain = (plan / now - 1) * 100
    if gain < _bar(): return [], []
    return [act('Bish', 'Worship', f"Worship: run corgan's '{o.get('label')}' plan on {df.get('trial_name')}",
                f"souls {short(now)} -> {short(plan)}/hr (+{gain:.0f}%), best wave {o.get('meanBestWave')}", 2, 0,
                'worship.json', d['save_utc'])], []


def adapt_cards(latest_utc):
    """cards.json (T128). His rows = which character farms which card fastest on which AFK map. That is an AFK map choice
    (park = Layer 2), not a before-parking step = no line here (my read). Feeds park later."""
    return [], ([] if load('cards') else ['cards'])


STEP_NICE = {'world_progress': 'map progress', 'spelunk': 'Spelunking caves', 'death_note': 'Death Note kills', 'combat': 'kills'}
VERB = {'gates': 'opens', 'feeds': 'feeds', 'boosts': 'boosts'}


def plain_step(k):
    at = f" ({k['at']})" if k.get('at') else ''
    return f"{STEP_NICE.get(k['from'], k['from'].replace('_', ' '))} {VERB.get(k['kind'], k['kind'])} {STEP_NICE.get(k['serves'], k['serves'].replace('_', ' '))}{at}"


# Queue 64 (T134): timing reminders only when they apply, checked on the save, never a standing "check X" line.
KPK_VOTE = 5            # Toolbox voteBallot bonuses[5] = VoteBon5 "x Kill per Kill" (Toolbox parser, T134)
BALLOT_WEEK, BALLOT_OFFSET = 604800, 197860   # Toolbox pages/account/world-2/vote-ballot.jsx weekLeft(GlobalTime, offset)


def timing_line(l):
    """shrines: shown only when a shrine has placed False. ballot (kills-per-kill): shown only when Kill per Kill is on this
    week's ballot, leads the live vote, and the ballot week ends within 24h of the save. Votes missing from the save
    (carried) = say so, never guess."""
    try:
        root = str(Path(__file__).resolve().parent.parent)
        if root not in sys.path: sys.path.insert(0, root)
        from model import data as Dm
        D = Dm.load()
        if l['from'] == 'shrines':
            off = [s['name'].replace('_', ' ') for s in D.get('account.shrines') if not s.get('placed')]
            return f"shrines: place {', '.join(off)} before large AFK claims (XP lost otherwise)" if off else None
        if l['from'] == 'ballot':
            if Dm.carried(D.stamp).get('serverVars'):
                return "ballot: this week's votes aren't in this save; check in game for a Kill per Kill vote before claiming"
            sv = D.get('account.serverVars')
            cats, pct = (sv.get('voteCategories') or [])[1:], sv.get('votePercent') or []
            if KPK_VOTE not in cats: return None
            i = cats.index(KPK_VOTE)
            if (pct[i] if i < len(pct) else 0) < max(pct or [0]): return None
            t = float(D.get('account.timeAway.GlobalTime'))
            left_h = (BALLOT_WEEK - (t + BALLOT_OFFSET) % BALLOT_WEEK) / 3600
            if left_h > 24: return None
            return f"ballot: Kill per Kill leads the vote ({pct[i]}%) and the week ends in ~{left_h:.0f}h; bank AFK, claim after it starts"
    except Exception as e:  # DataMissing or odd save: say it, never drop silently
        return f"{l['from']}: couldn't check this save ({type(e).__name__})"
    return f"{l['from']}: {l['what']}"


def park(latest_utc, ch_info=None, links=()):
    """AFK park (A: Zack T105): never class EXP; park = the character's step in the main-goal chain. AFK results only
    rate maps, so the map pick = most credited kills (feeds Death Note / drop rate / map pushes); the chain link that
    makes kills the need is named when the chain has one. Timing links into combat (shrines, ballot) are shown before
    the claim. Non-combat chain steps (e.g. Spelunking) are actions, not parks, until their adapters exist."""
    a = load('afk')
    if not a: return {}
    kill_step, kill_node = None, None
    if ch_info:
        if ch_info['node'] in KILL_NODES: kill_step, kill_node = f"main goal {ch_info['goal']}", ch_info['node']
        else:
            k = next((s for s in ch_info['steps'] if s['from'] in KILL_NODES), None)
            if k: kill_step, kill_node = plain_step(k), k['from']
    before = [t for t in (timing_line(l) for l in links if l['to'] == 'combat' and l['kind'] == 'timing') if t]
    out = {}
    for ch in a['characters']:
        nick = FULL.get(ch['name'], ch['name'])
        ok = [m for m in ch['maps'] if (m.get('survivability') or 0) >= 100 and not m.get('partial')]
        if not ok: out[nick] = {'text': 'Park: no safe AFK map in the sim', 'why': '', 'src': 'afk.json'}; continue
        # Death Note step = raw kill count; map push / no kill step = highest world it clears safely, most kills there
        # (my read: W1 kills don't move later-world progress)
        if kill_node == 'death_note':
            k = max(ok, key=lambda m: m.get('kill_credit') or 0)
        else:
            k = max(ok, key=lambda m: (m.get('world') or 0, m.get('kill_credit') or 0))
        why = f"{short(k['kill_credit'])} credited kills per {k['claim_hours']}h"
        why += f"; {kill_step}, highest world it clears safely" if kill_step and kill_node != 'death_note' else (
            f"; chain: {kill_step}" if kill_step else "; no kill step in the main-goal chain: highest safe world (my read)")
        out[nick] = {'text': f"Park AFK: W{k['world']} {k['map']}", 'why': why, 'switch_hours': k.get('claim_hours'),
                     'before_claim': before, 'src': 'afk.json', 'save_utc': a['save_utc'], 'age_h': age(a['save_utc'], latest_utc)}
    return out


def adapt_obols(latest_utc):
    """Queue 30 d (T223). model/obols.py on the latest save: retool/upgrade lines per character board (Family board ->
    Global), Slab missing obols -> Global, Glacial Guild times (model/events.py) on Global only while the Knight obol
    is missing from the Slab. Gains are raw roll gaps, not stat-descriptor %, so the 0.1% bar is not applied yet
    (queue 30 e)."""
    import obols, events
    from data import load as _load
    D = _load(); r = obols.build(D); save = r['save']; out = []
    for who in ORDER + ['Family']:
        for i, t in enumerate(obols.card_lines(r, who)):
            out.append(act('Global' if who == 'Family' else who, 'Obols', t.split(':')[0], t.split(':', 1)[1].strip() if ':' in t else '',
                           3, i, 'obols.py', save))
    for i, t in enumerate(obols.slab_lines(r['slab'])[1:]):
        out.append(act('Global', 'Obols', t.split(':')[0], (t.split(':', 1)[1].strip() if ':' in t else '')
                       + f"; Slab {r['slab']['obtained']} of {r['slab']['total']}", 3, 100 + i, 'obols.py', save))
    if any(m['raw'] == 'ObolKnight' for m in r['slab']['missing']):
        ev = events.lines(D)
        if ev.get('error'): return out, [f"ERROR events: {ev['error']}"]
        if ev.get('glacial_text'):
            out.append(act('Global', 'Obols', 'Glacial Guild: ' + ev['glacial_text'][0].split(': ', 1)[1],
                           'Knight obol for the Slab drops there (Ice Guard, 1 in 60, Griffy)', 2, 0, 'events.py', save,
                           items=[t.split(': ', 1)[1] for t in ev['glacial_text'][1:5]]))
    return out, []


# ---------------- brain ----------------

def goal_gaps(goals, acts):
    """PLAN 7.3/7.4 (T129). Per active goal: its lines (now tier 1), and the efficiency gap code can count: same-card
    lines the goal now sits ahead of that would have ranked first without it (higher tier, or same tier and higher need).
    Goal targets are Zack's words, not numbers his optimizers take, so no % gap is computed (never guessed, PLAN 1.1).
    An active goal whose system gave no lines this pull is shown, never silent."""
    out = []
    for g in goals:
        mine = [a for a in acts if a.get('goal') == g['id']]
        jumped = []
        for a in mine:
            ft = a.get('goal_from_tier')
            if not ft: continue
            for b in acts:
                if b is a or b.get('goal') or b['who'] != a['who']: continue
                if b['tier'] < ft or (b['tier'] == ft and b['need'] > a['need']):
                    if b not in jumped: jumped.append(b)
        top = max(jumped, key=lambda b: (-b['tier'], b['need']), default=None)
        out.append({'id': g['id'], 'system': g['system'], 'lines': len(mine),
                    'moved_up': sum(1 for a in mine if a.get('goal_from_tier')), 'jumped': len(jumped),
                    'jumped_need': max((b['need'] for b in jumped), default=0),
                    'jumped_top': f"{top['who']}: {top['text']}" if top else None,
                    'note': None if mine else f"no {g['system']} lines this pull (no results file or nothing to do): goal has no effect"})
    return out


def build():
    snap, latest_utc = latest_save()
    need, top = needs()
    acts, missing = adapt_upgrades(latest_utc)
    for f in (adapt_spelunk, adapt_refinery, adapt_cogs, adapt_jelly, adapt_research, adapt_sneak, adapt_killroy,
              adapt_cooking, adapt_farming, adapt_sailing, adapt_vman,
              adapt_royal, adapt_dropdmg, adapt_fountain, adapt_jar,
              adapt_statues, adapt_clamworks, adapt_cglunko, adapt_opal, adapt_monument, adapt_glimbo,
              adapt_prisma, adapt_minehead, adapt_fishing, adapt_coinmulti, adapt_pickle,
              adapt_traps, adapt_deathnote, adapt_printer, adapt_ribbons,
              adapt_coralkid, adapt_worship, adapt_cards, adapt_obols):
        try:                                          # T154 queue 67: one crashed adapter no longer takes down the rest
            a2, m2 = f(latest_utc); acts += a2; missing += m2
        except Exception as e:
            missing.append(f"ERROR {f.__name__.removeprefix('adapt_')}: {e}")
    try:                                              # T200: approved spec lines (docs/spec-approved-T200.md)
        import brain_spec
        acts, m3 = brain_spec.build(acts, act, FULL); missing += m3
    except Exception as e:
        missing.append(f"ERROR spec lines: {e}")
    try:                                              # queue 93: ready-to-claim checks (model/ready.py)
        import ready
        a4, m4 = ready.build(act, FULL); acts += a4; missing += m4
    except Exception as e:
        missing.append(f"ERROR ready: {e}")
    links, how, lev = graph(), howto(), open_levers()
    ch_info = chain(top, links, how, lev)
    inh = inherited(need, links)
    chain_nodes = {ch_info['node']} | {x['from'] for x in ch_info['steps']} if ch_info else set()
    goals = active_goals()
    gsys = {node(g['system']): g for g in goals}
    for a in acts:                                    # goals 7.3: an active goal pulls its system's lines to tier 1
        a['need'] = need.get(a['system'].lower(), 0)
        g = gsys.get(node(a['system']))
        if g:
            a['goal'] = g['id']
            if a['tier'] > 1: a['goal_from_tier'] = a['tier']; a['tier'] = 1
        n = node(a['system']); i = inh.get(n)
        if i and i[0] > a['need']:                    # 60b: gates / feeds / boosts a bigger need -> takes its score
            a['need'] = i[0]; a['serves'] = f"{i[2]['kind']} {i[1]}: {i[2]['what']}" + (' (my read)' if i[2]['my_read'] else '')
        if n in chain_nodes: a['chain'] = True
        if ch_info and n == ch_info['node']: a['main'] = True   # T141 queue 66: plan block lists computed lines on the main goal
        a['age_h'] = age(a['save_utc'], latest_utc)
    try: acts = brain_spec.spend_step(acts)           # spec 16/17: one spend walk per resource, after chain flags
    except Exception as e: missing.append(f"ERROR spec spend_step: {type(e).__name__} {e}")
    acts.sort(key=lambda a: (a['tier'], -a['need'], not a.get('chain'), a['system'], a['rank']))
    goal_info = goal_gaps(goals, acts)
    parks = park(latest_utc, ch_info, links)
    try: brain_spec.good_until(parks, FULL)            # spec 50
    except Exception as e: missing.append(f"ERROR spec good_until: {e}")
    cards = {}
    for nick in ['Global'] + ORDER:
        cards[nick] = {'actions': [a for a in acts if a['who'] == nick], 'park': parks.get(nick)}
    cards['Global']['actions'] = brain_spec.group_global(cards['Global']['actions'])   # spec 49
    bc = next((p.get('before_claim') for p in parks.values() if p.get('before_claim')), None)
    if bc: cards['Global']['before_claim'] = bc
    return {'snapshot': snap, 'latest_utc': latest_utc, 'main_goal': top, 'chain': ch_info,
            'levers_json': lev is not None,
            'active_goals': [g['id'] for g in goals], 'goal_gaps': goal_info, 'page_lists': PAGE,
            'adapters_todo': ADAPTERS_TODO + missing, 'cards': cards,
            'adapter_errors': [m.removeprefix('ERROR ') for m in missing if m.startswith('ERROR ')]}


def md(b, only=None):
    out = [f"# Layer 2 brain v1, save {b['snapshot']}",
           f"Main goal: {b['main_goal']['section']} ({b['main_goal']['why']})" if b.get('main_goal') else 'Main goal: none',
           f"Active goals: {', '.join(b['active_goals']) or 'none'}",
           *[f"- goal {x['id']}: {x['note']}" if x['note'] else
             f"- goal {x['id']}: {x['lines']} {x['system']} lines first ({x['moved_up']} moved up); efficiency gap: "
             f"{x['jumped']} higher-ranked lines pushed back" + (f", biggest {x['jumped_top']} (need {x['jumped_need']})" if x['jumped'] else '')
             + "; % cost not computed (target is not an optimizer input)" for x in b.get('goal_gaps') or []],
           f"Not read yet (adapters to build): {', '.join(b['adapters_todo'])}", '']
    c = b.get('chain')
    if c and not only:
        out.append(f"## Main-goal chain: {c['goal']}" + ('' if b.get('levers_json') else ' (levers.json not in repo: open-lever counts skipped)'))
        for h in c['howto']: out.append(f"- how: {h['how']} [{h['source']}]")
        for s in c['steps']:
            lv = f", {s['open_levers']} open levers" if s.get('open_levers') else ''
            out.append(f"- {'  ' * (s['depth'] - 1)}{s['from']} {s['kind']} {s['serves']}{(' at ' + str(s['at'])) if s.get('at') else ''}: "
                       f"{s['what']} [{'my read' if s['my_read'] else s['source']}]{lv}")
            for h in s.get('howto') or []: out.append(f"  {'  ' * (s['depth'] - 1)}- how: {h['how']} [{h['source']}]")
        out.append('')
    for nick, c in b['cards'].items():
        if only and nick != only: continue
        out.append(f"## {nick}")
        for a in c['actions']:
            ag = f" [save {a['age_h']}h older]" if a.get('age_h') else ''
            if a.get('failed_on'): ag += f" [optimizer failed on {a['failed_on']}]"
            sv = f" [{a['serves']}]" if a.get('serves') else ''
            out.append(f"- T{a['tier']} {a['text']} ({a['why']}){sv}{ag}")
            for it in a.get('items') or []: out.append(f"    - {it}")
        for x in c.get('before_claim') or []: out.append(f"- Before claiming AFK (all): {x}")
        p = c.get('park')
        if p:
            out.append(f"- {p['text']}, {p.get('good_until') or ''} ({p['why']})")
        out.append('')
    return '\n'.join(out)


def mark_failed(b):
    """T132 queue 63: runner writes results/corgan/run-status.json each daily run. A system that was due on the latest
    save but wrote nothing is listed as failed; its lines (old file) get failed_on, so the card says so instead of quietly
    showing old numbers. Status from an older save = that run's own failures, still shown (results stay that old)."""
    try: st = json.load(open(RES / 'run-status.json'))
    except Exception: return b
    bad = st.get('failed') or []
    b['failed'] = {'save': st.get('snapshot'), 'systems': bad, 'run_utc': st.get('utc')} if bad else None
    for c in (b.get('cards') or {}).values():
        for a in (c.get('actions') or []) + ([c['park']] if c.get('park') else []):
            if (a.get('src') or '').removesuffix('.json') in bad: a['failed_on'] = st.get('snapshot')
    return b


if __name__ == '__main__':
    b = mark_failed(build())
    if len(sys.argv) > 1: print(md(b, sys.argv[1])); sys.exit()
    json.dump(b, open(ROOT / 'plans' / 'brain.json', 'w'), indent=1, default=list)
    (ROOT / 'plans' / 'brain.md').write_text(md(b))
    n = sum(len(c['actions']) for c in b['cards'].values())
    print(f"brain v1: {n} actions, {len(b['adapters_todo'])} adapters to build")
