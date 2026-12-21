"""Queue 96 step 2 (docs/spec-96.md, A: Zack T236): one code path, 5 blocks for every system in system_index.yaml.
Run: python3 model/layers.py  -> plans/layers.json + plans/systems/<key>.html + plans/systems/index.html
Block 1 Behind   = AutoReview stage of the system vs account stage (stage group where most unmaxed sections sit).
Block 2 Creators = `stages:` yaml block in brain/systems/<key>.md (none yet = creator gap, labeled).
Block 3 Data     = each driver's `data:` path read through model/data.py (DataMissing shown, never guessed).
Block 4 Steps    = brain.json action lines for the system, kept only if they pass the move validator.
Block 5 Consider = active-goal cost (brain goal_gaps); shared resources + rare windows = later batches.
Time weight on block 1 (Zack 12-10; T239 A: Zack "A"): days to next tier measured from the AutoReview trend over up to
30 days of saves (snapshots + state/review_history). Sections that moved sort faster-first within the same behind score;
sections that did not move stay unweighted and say so."""
import json, re, sys, html
from collections import Counter
from pathlib import Path
import yaml
sys.path.insert(0, str(Path(__file__).parent))
from tbhelp import ROOT, SNAP
import priority

STAGES = ['Early W6', 'Mid W6', 'Late W6', 'Early W7', 'Mid W7', 'Late W7', 'Practical Max', 'True Max']
_t = priority._t


def norm(s):
    return re.sub(r'[^a-z0-9]', '', (s or '').lower())


def ar_sections():
    """AutoReview section -> stage it sits at. A section listed under group G (not met) sits one stage below G."""
    out = {}
    for g in priority._groups():
        name = re.sub(r' rated sections?$', '', g['name'])  # T267: AutoReview says 'rated section' when a stage holds one section
        if name not in STAGES: continue
        gi = STAGES.index(name)
        for tab in g['items']:
            for i in tab['items']:
                met = _t(i['cur']) >= _t(i['goal'])
                si = gi if met else gi - 1
                out[i['label']] = {'stage_i': si, 'stage': STAGES[si] if si >= 0 else 'before Early W6',
                                   'next': None if met else name, 'cur': _t(i['cur']), 'goal': _t(i['goal']), 'maxed': met and name == 'True Max'}
    return out


def account_stage(sec):
    c = Counter(v['stage_i'] for v in sec.values() if not v['maxed'])
    return c.most_common(1)[0][0] if c else len(STAGES) - 1


# ---------- block 2/3 ----------
def stages_block(key):
    p = ROOT / 'brain' / 'systems' / f'{key}.md'
    if not p.exists(): return []
    m = re.search(r'<!-- STAGES:START -->\s*```yaml\n(.*?)```', p.read_text(), re.S)
    if not m: return []
    return (yaml.safe_load(m.group(1)) or {}).get('stages') or []


def stall_tracked(key, rows):
    """Queue 102 (T254): same rule as model/goals.py stall_src: GOAL now_path, else any stages driver with a data path."""
    if any(d.get('data') for r in rows for d in (r.get('drivers') or []) if isinstance(d, dict)): return True
    p = ROOT / 'brain' / 'systems' / f'{key}.md'
    return p.exists() and 'now_path' in p.read_text()


def read_drivers(rows, D):
    out = []
    for r in rows:
        for d in r.get('drivers') or []:
            if not d.get('data'):
                out.append({'driver': d.get('name'), 'now': None, 'target': d.get('target'), 'note': 'no data path yet'}); continue
            try: now = D.get(d['data']) if D else None; note = None
            except Exception as e: now, note = None, f'DataMissing: {e}'
            out.append({'driver': d.get('name'), 'now': now, 'target': d.get('target'), 'note': note})
    return out


# ---------- block 4 validator ----------
VAGUE = [r'^\s*spend\b(?!.*\d+\s*(x|->|levels?\b.*:))', r'\b\d+ of \d+ \w+ (banked|done)\b', r'\breview\b', r'\bcheck\b']


def INFO(t):
    """T240 (96 d): info lines are never moves: 'Next unlock: X at N', indented progress rows '  Crops Discovered: 294 of 300'."""
    body = t.split(':', 1)[1] if ':' in t else t
    return bool(re.match(r'\s*next unlock\b', body, re.I) or re.match(r'\s{2,}\S', body))


VERBS = r'(swap|put|place|claim|buy|equip|move|vote|switch|craft|make|fire|hire|collect|delete|deposit|trade|unlock|turn in|traps?|use|finish|kill)'


def named_move(t):
    """T238 (queue 96 2b): numberless line kept when it is a concrete verb + a named target ('swap Chocolatey Chip for Wood Chip',
    'claim Crystal Island', 'put Quenchie on the shiny fence', 'Traps on Honker for ...'). Vague verbs (spend/review/check) never pass."""
    body = t.split(':', 1)[1] if ':' in t else t
    body = re.sub(r'^\s*[\w\- ]+:\s*', '', body.strip())  # 'Totle: switch ...', 'Level-up points: put ...'
    body = re.sub(r'^to [^,]+,\s*', '', body, flags=re.I)  # 'to push it, kill ...'
    return bool(re.match(rf'{VERBS}\b', body, re.I) and re.search(r'\b[A-Z][A-Za-z]+', body[1:]))


def is_move(text):
    """A move = an action verb with a named target and a number, or a named move (named_move). Drops 'spend land rank points', '4 of 11 fights banked'."""
    t = text or ''
    if INFO(t): return False
    if not re.search(r'\d', t): return named_move(t)
    if any(re.search(v, t, re.I) for v in VAGUE) and not re.search(r'->|\bx\d', t): return False
    return True


def steps(acts):
    kept, dropped = [], []
    for a in acts:
        items = a.get('items') or []
        cand = [f"{a['text'].split(':')[0]}: {i}" for i in items] if items else [a['text']]
        for c in cand:
            (kept if is_move(c) else dropped).append({'who': a.get('who'), 'text': c, 'why': a.get('why'), 'gain_rank': a.get('rank', 0)})
    return kept, dropped


def trend():
    """Section -> (days to next tier or None, days of history). Oldest AutoReview within 30 days vs now."""
    from datetime import datetime, timedelta
    ts = lambda n: datetime.strptime(n[:13], '%Y%m%dT%H%M')
    now = ts(SNAP.name); cands = []
    for d in (ROOT / 'snapshots').iterdir():
        if re.match(r'\d{8}T\d{4}$', d.name) and (d / 'review.json.gz').exists(): cands.append((ts(d.name), d / 'review.json.gz'))
    h = ROOT / 'state' / 'review_history'
    for f in (h.iterdir() if h.exists() else []): cands.append((ts(f.name), f))
    cands = [c for c in cands if now - timedelta(days=30) <= c[0] < now]
    if not cands: return {}, 0
    t0, f0 = min(cands); span = (now - t0).total_seconds() / 86400
    keep = priority._review_file
    try:
        priority._review_file = f0; old = ar_sections()
    finally:
        priority._review_file = keep
    new = ar_sections(); out = {}
    for k, b in new.items():
        if b['next'] is None or k not in old: continue
        d = b['cur'] - old[k]['cur']
        out[k] = round((b['goal'] - b['cur']) / (d / span), 1) if d > 0 else None
    return out, round(span, 1)


# ---------- build ----------
def build():
    idx = yaml.safe_load(open(ROOT / 'model' / 'system_index.yaml'))
    brain = json.load(open(ROOT / 'plans' / 'brain.json'))
    sec = ar_sections(); acc = account_stage(sec); tr, span = trend()
    try:
        import data; D = data.load()
    except Exception: D = None
    # action lines by system key
    alias = {}
    for k, v in idx.items():
        alias[norm(k)] = k
        for a in v.get('autoreview') or []: alias.setdefault(norm(a), k)
        for a in v.get('actions') or []: alias[norm(a)] = k
    acts, unmatched = {}, Counter()
    for who, c in brain['cards'].items():
        for a in c.get('actions') or []:
            k = alias.get(norm(a.get('system')))
            if k == 'lab_mainframe':  # T238: Lab lines split by what they touch
                tx = str(a.get('text') or '').lower()
                k = 'lab_jewels' if 'jewel' in tx else 'lab_chips' if 'chip' in tx else k
            if k: acts.setdefault(k, []).append({**a, 'who': a.get('who') or who})
            else: unmatched[a.get('system')] += 1
    gaps = {g['system']: g for g in brain.get('goal_gaps') or []}
    systems = []
    for k, v in idx.items():
        ars = [a for a in v.get('autoreview') or [] if a in sec]
        if ars:
            w_name = min(ars, key=lambda a: (sec[a]['stage_i'], sec[a]['cur'] - sec[a]['goal'])); w = sec[w_name]
            sg = acc - w['stage_i']; tg = max(w['goal'] - w['cur'], 0)
            b1 = {'rated': True, 'stage': w['stage'], 'account_stage': STAGES[acc], 'stage_gap': sg, 'tier': w['cur'], 'next_tier': w['goal'],
                  'next_stage': w['next'], 'score': max(sg, 0) * max(tg, 1) if sg > 0 else 0, 'days_to_next_tier': tr.get(w_name),
                  'time_weight': (f'about {tr[w_name]} days to next tier (trend over {span} days)' if tr.get(w_name) is not None else f'no tier movement in {span} days: unweighted'), 'sections': ars}
        else:
            b1 = {'rated': False, 'stage': None, 'account_stage': STAGES[acc], 'stage_gap': None, 'score': 0,
                  'note': 'AutoReview does not rate it: needs a creator ladder in the stages block, else my read'}
        rows = stages_block(k)
        b2 = rows or [{'label': 'my read', 'note': 'no creator rows yet: on the creator gap list'}]
        kept, dropped = steps(acts.get(k, []))
        b5 = [{'kind': 'next unlock', 'text': d['text'].split(':', 1)[1].strip()} for d in dropped if re.match(r'\s*next unlock', d['text'].split(':', 1)[-1], re.I)]
        b5 += [{'kind': 'ranked list', 'text': t} for t in (brain.get('page_lists') or {}).get(k, [])]  # T251: Prisma, ribbons
        if not stall_tracked(k, rows): b5.append({'kind': 'stall', 'text': 'stall not tracked: no live value or stages driver for this system yet'})  # queue 102 (T254)
        if k in gaps: b5.append({'kind': 'active goal cost', 'text': f"active goal pushes back {gaps[k]['moved_up']} lines, biggest: {gaps[k]['jumped_top']}"})
        systems.append({'key': k, 'owners': v.get('owners') or [], 'behind': b1, 'creators': b2, 'creator_gap': not rows,
                        'data': read_drivers(rows, D), 'steps': kept, 'dropped_non_moves': dropped, 'consider': b5})
    systems.sort(key=lambda s: (-(s['behind']['score']), -(s['behind']['stage_gap'] or -99), s['behind'].get('days_to_next_tier') is None,
                                s['behind'].get('days_to_next_tier') or 0, not s['steps'], s['key']))
    out = {'snapshot': SNAP.name, 'account_stage': STAGES[acc], 'n': len(systems),
           'creator_gaps': sum(s['creator_gap'] for s in systems), 'unmatched_action_systems': dict(unmatched), 'systems': systems}
    json.dump(out, open(ROOT / 'plans' / 'layers.json', 'w'), indent=1, default=str)
    pages(out)
    return out


# ---------- site ----------
CSS = 'body{font:15px system-ui;max-width:760px;margin:auto;padding:12px;background:#111;color:#eee}a{color:#8cf}h2{margin-top:22px;border-bottom:1px solid #333}.g{height:10px;background:#333;border-radius:5px}.g i{display:block;height:10px;border-radius:5px;background:#e55}.m{color:#999}li{margin:4px 0}'


def esc(x): return html.escape(str(x if x is not None else ''))


def gauge(b):
    if not b['rated']: return '<p class="m">Not rated by AutoReview</p>'
    gap = max(b['stage_gap'], 0); pct = min(gap / 4, 1) * 100
    return (f'<div class="g"><i style="width:{pct:.0f}%"></i></div><p>{esc(b["stage"])}, tier {b["tier"]} of {b["next_tier"]}. '
            f'Account: {esc(b["account_stage"])}. {gap} stage(s) behind.</p>')


def pages(out):
    d = ROOT / 'plans' / 'systems'; d.mkdir(exist_ok=True)
    head = lambda t: f'<!doctype html><meta name=viewport content="width=device-width"><title>{esc(t)}</title><style>{CSS}</style>'
    rows = []
    for s in out['systems']:
        b = s['behind']
        li = lambda xs, f: '<ul>' + ''.join(f'<li>{f(x)}</li>' for x in xs) + '</ul>' if xs else '<p class="m">None yet</p>'
        body = (f'{head(s["key"])}<p><a href="index.html">All systems</a> · save {esc(out["snapshot"])}</p><h1>{esc(s["key"].replace("_", " ").title())}</h1>'
                f'{gauge(b)}<h2>1. Behind</h2><p>Score {b["score"]}' + (f', time weight {b.get("time_weight")}' if b['rated'] else f'. {esc(b.get("note"))}') + '</p>'
                f'<h2>2. What creators say</h2>{li(s["creators"], lambda r: esc(r.get("label") or r.get("stage")) + ": " + esc(r.get("note") or r.get("text")) + (" (" + esc(r.get("source")) + ")" if r.get("source") else ""))}'
                f'<h2>3. Your data vs that</h2>{li(s["data"], lambda r: esc(r["driver"]) + ": " + esc(r["now"]) + " vs " + esc(r["target"]) + (" <span class=m>" + esc(r["note"]) + "</span>" if r["note"] else ""))}'
                f'<h2>4. Steps to the next tier</h2>{li(s["steps"], lambda r: esc(r["who"]) + ": " + esc(r["text"]) + " <span class=m>" + esc(r["why"]) + "</span>")}'
                f'<h2>5. Things to consider</h2>{li(s["consider"], lambda r: esc(r["text"]))}')
        (d / f'{s["key"]}.html').write_text(body)
        rows.append(f'<li><a href="{s["key"]}.html">{esc(s["key"].replace("_", " "))}</a> <span class=m>'
                    + (f'{esc(b["stage"])}, {max(b["stage_gap"], 0)} behind' if b['rated'] else 'not rated') + f', {len(s["steps"])} steps</span></li>')
    (d / 'index.html').write_text(f'{head("Systems")}<h1>Systems, most behind first</h1><p>Save {esc(out["snapshot"])} · account stage {esc(out["account_stage"])} · '
                                  f'{out["creator_gaps"]} of {out["n"]} have no creator rows yet</p><ol>{"".join(rows)}</ol>')


if __name__ == '__main__':
    o = build()
    print(o['snapshot'], 'account', o['account_stage'], 'systems', o['n'], 'creator gaps', o['creator_gaps'], 'unmatched', o['unmatched_action_systems'])
    for s in o['systems'][:10]:
        b = s['behind']; print(f"{s['key']:22} {str(b['stage']):12} gap {b['stage_gap']} score {b['score']} steps {len(s['steps'])} dropped {len(s['dropped_non_moves'])}")
