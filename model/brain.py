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
AFK park: from results/corgan/afk.json (pick none = Layer 2). Metric = class EXP/hr among maps with full survivability,
  not partial (my read: the only rate every character shares); best credited-kills map shown beside it when different.
  Switch time = the sim's claim window (hours until the AFK claim fills).
Adapters done in v1: upgrades.json (34 systems), afk.json, equinox/emperor/islands timers. Remaining result files are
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
ADAPTERS_TODO = ['cogs', 'jelly', 'research', 'sneak', 'killroy', 'cooking', 'farming', 'sailing', 'vman', 'spelunk',
                 'royal', 'dropdmg', 'fountain', 'jar', 'statues', 'clamworks', 'cglunko', 'opal', 'prisma', 'monument',
                 'glimbo', 'minehead', 'fishing', 'coinmulti', 'pickle', 'traps', 'refinery', 'deathnote', 'printer',
                 'coralkid', 'worship', 'cards', 'statengine (on demand)']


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
        for rank, (_, cost, key, cidx, t, r) in enumerate(sorted(cand, key=lambda c: (c[0], c[1]))):
            cur = r.get('cost_currency') or s.get('currency')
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
                           2, rank, f'upgrades.json:{sk}', save, key=key, n_stats=len(t['stats'])))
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


def park(latest_utc):
    a = load('afk')
    if not a: return {}
    out = {}
    for ch in a['characters']:
        nick = FULL.get(ch['name'], ch['name'])
        ok = [m for m in ch['maps'] if (m.get('survivability') or 0) >= 100 and not m.get('partial')]
        if not ok: out[nick] = {'text': 'Park: no safe AFK map in the sim', 'why': '', 'src': 'afk.json'}; continue
        e = max(ok, key=lambda m: m.get('exp_per_hr') or 0)
        k = max(ok, key=lambda m: m.get('kill_credit') or 0)
        why = f"best class EXP: {short(e['exp_per_hr'])}/hr (my read on the metric)"
        if k is not e: why += f"; most kills instead: W{k['world']} {k['map']} ({short(k['kill_credit'])} credited per {k['claim_hours']}h)"
        out[nick] = {'text': f"Park AFK: W{e['world']} {e['map']}", 'why': why, 'switch_hours': e.get('claim_hours'),
                     'src': 'afk.json', 'save_utc': a['save_utc'], 'age_h': age(a['save_utc'], latest_utc)}
    return out


# ---------------- brain ----------------

def build():
    snap, latest_utc = latest_save()
    need, top = needs()
    acts, missing = adapt_upgrades(latest_utc)
    goals = active_goals()
    gsys = {g['system'].lower(): g for g in goals}
    for a in acts:                                    # goals 7.3: an active goal pulls its system's lines to tier 1
        g = gsys.get(a['system'].lower())
        if g and a['tier'] > 1: a['tier'] = 1; a['goal'] = g['id']
        a['need'] = need.get(a['system'].lower(), 0)
        a['age_h'] = age(a['save_utc'], latest_utc)
    acts.sort(key=lambda a: (a['tier'], -a['need'], a['system'], a['rank']))
    parks = park(latest_utc)
    cards = {}
    for nick in ['Global'] + ORDER:
        cards[nick] = {'actions': [a for a in acts if a['who'] == nick], 'park': parks.get(nick)}
    return {'snapshot': snap, 'latest_utc': latest_utc, 'main_goal': top,
            'active_goals': [g['id'] for g in goals],
            'adapters_todo': ADAPTERS_TODO + missing, 'cards': cards}


def md(b, only=None):
    out = [f"# Layer 2 brain v1, save {b['snapshot']}",
           f"Main goal: {b['main_goal']['section']} ({b['main_goal']['why']})" if b.get('main_goal') else 'Main goal: none',
           f"Active goals: {', '.join(b['active_goals']) or 'none'}",
           f"Not read yet (adapters to build): {', '.join(b['adapters_todo'])}", '']
    for nick, c in b['cards'].items():
        if only and nick != only: continue
        out.append(f"## {nick}")
        for a in c['actions']:
            ag = f" [save {a['age_h']}h older]" if a.get('age_h') else ''
            out.append(f"- T{a['tier']} {a['text']} ({a['why']}){ag}")
        p = c.get('park')
        if p: out.append(f"- {p['text']}, switch in ~{p.get('switch_hours')}h ({p['why']})")
        out.append('')
    return '\n'.join(out)


if __name__ == '__main__':
    b = build()
    if len(sys.argv) > 1: print(md(b, sys.argv[1])); sys.exit()
    json.dump(b, open(ROOT / 'plans' / 'brain.json', 'w'), indent=1, default=list)
    (ROOT / 'plans' / 'brain.md').write_text(md(b))
    n = sum(len(c['actions']) for c in b['cards'].values())
    print(f"brain v1: {n} actions, {len(b['adapters_todo'])} adapters to build")
