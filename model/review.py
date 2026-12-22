"""Claude's review step (T271, A: Zack 2026-12-21): pull > optimizers > review > cards.
Decisions live in brain/review.yaml (written by Claude after reading the system pages). This applies them to plans/brain.json
on every pull, for free: numbers in a decision come from its calculator, so they stay live. Anything without a live decision
is marked "not reviewed yet". A decision ends when its `until` stops being true; then the raw optimizer lines come back.
A broken decision never hides anything: raw lines stay and the card page says what broke.
Run after model/brain.py, before model/cards_new.py: python3 model/review.py   |   check only: python3 model/review.py --check"""
import importlib, json, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent


def cited(c, G):
    """Every creator cite must match a real tagged claim (video + time)."""
    vid, t = c.split(' ')[:2]
    return any(x['vid'] == vid and (x['t'] or '-') == t for v in G.values() for x in v)


def keep_raw(c, name, d):
    """T277: the review agrees with the optimizer's own lines, so they stay and count as reviewed. drop_items = a regex for list items that
    clash with the decision, fold = several one-step lines of this system become one line with a list. Safe to run twice."""
    raw = [a for a in c['actions'] if a.get('system') == name and not str(a.get('src')).startswith('review:')]
    for a in raw:
        a['reviewed'] = d['reviewed_save']
        if d.get('drop_items') and a.get('items'):
            n = len(a['items']); a['items'] = [i for i in a['items'] if not re.search(d['drop_items'], i)]
            a['text'] = re.sub(rf'\b{n}\b', str(len(a['items'])), a['text'])      # '9 things to do' keeps counting right
    if d.get('fold') and len(raw) > 1:
        raw[0]['items'] = [re.sub(rf'^{re.escape(name)}: ', '', a['text']) + (f" ({a['why']})" if a.get('why') else '') for a in raw]
        raw[0]['text'], raw[0]['why'] = f"{name}: {d['fold']}", d['fold_why']; raw[0].pop('spend', None)
        c['actions'] = [a for a in c['actions'] if not any(a is x for x in raw[1:])]


def apply(b, D, G):
    errs, done = [], {}
    cards = b['cards']; parks = False; mains = {}   # T273: several decisions can offer a main goal, the account ranking picks
    for d in D.get('decisions') or []:
        name = d['system']
        rs = d.get('replaces_src') or f'review:{name}'; mine = f'review:{name}' if rs == 'any' else rs      # T276: 'any' = the decision covers every raw line of its system, whatever file it came from
        try:
            mod, _, fn = d['calc'].partition(':'); calc = getattr(importlib.import_module(mod), fn or 'build')()      # 'module' or 'module:function'
            (ROOT / 'model' / f"{d['calc'].replace(':', '_')}.json").write_text(json.dumps(calc, indent=1))
            if any(calc.get(k) != v for k, v in (d.get('until_changes') or {}).items()):
                b.setdefault('review_ended', []).append(f"{name}: {d['ends']}"); continue
            bad = [c for c in d.get('cites') or [] if not cited(c, G)]
            if bad: raise ValueError(f'creator cite not found: {bad}')
            new = []
            for i, l in enumerate(d.get('lines') or []):
                if l.get('needs') and not calc.get(l['needs']): continue      # e.g. no payable trade in the list
                if not l.get('why'): raise ValueError('a line has no reason')
                if l['who'] not in cards: raise ValueError(f"no card for {l['who']}")
                new.append({'who': l['who'], 'system': name, 'text': f"{name}: " + l['text'].format(**calc), 'why': l['why'].format(**calc),
                            'tier': 1, 'rank': i, 'src': mine, 'save_utc': calc.get('save_utc'), 'need': 0, 'goal': d.get('goal'),
                            'age_h': 0, 'reviewed': d['reviewed_save']})
        except Exception as e:
            errs.append(f"{name} review ({type(e).__name__}: {str(e)[:120]}), raw optimizer lines shown instead"); continue
        for c in cards.values():
            c['actions'] = [a for a in c.get('actions') or [] if (rs != 'any' and a.get('src') != rs) or a.get('system') != name]
            if new: c['actions'] = [a for a in c['actions'] if a.get('system') not in (d.get('also_drops') or [])]      # other systems' lines this decision covers
            if d.get('keeps_raw'): keep_raw(c, name, d)
        for a in reversed(new): cards[a['who']]['actions'].insert(0, a)
        if d.get('main_goal'):      # T272: the review's main goal replaces the scorer's pick; the old chain goes with it
            mains[name] = (d['main_goal'].format(**calc), new)
        if d.get('park'):
            for n, m in calc['maps'].items():      # later decisions in review.yaml win a character over earlier ones
                cards[n]['park'] = {'text': f'Park AFK: {m}', 'why': (calc.get('park_why') or {}).get(n) or (d['park']['team'] if n in calc['team'] else d['park']['rest']).format(**calc),
                                    'good_until': (calc.get('park_until') or {}).get(n) or (d['park'].get('until', '').format(**calc) if n in calc['team'] else ''), 'reviewed': True}
            parks = True
        done[name] = {'save': d['reviewed_save'], 'verdict': d['verdict'], 'ends': d['ends']}
    rank = {}
    try:
        rank = json.load(open(ROOT / 'model' / 'account_rank.json')); order = [x['system'] for x in rank['ranking']]
        if rank['snapshot'] != b.get('snapshot'): raise ValueError(f"ranking is from save {rank['snapshot']}")
    except Exception as e:
        errs.append(f'account ranking ({type(e).__name__}: {e})'); order = []
    if mains:
        name = min(mains, key=lambda n: order.index(n) if n in order else 99); why, new = mains[name]
        b['main_goal'] = {'section': name, 'why': why, 'reviewed': True}; b['chain'] = None
        for c in cards.values():
            for a in c['actions']: a.pop('main', None); a.pop('chain', None)
        for a in new: a['main'] = True
    b['review'] = {'systems': done, 'main_goal': bool(mains), 'parks': parks, 'ranking': rank.get('ranking') if order else None,
                   'rank_missing': rank.get('missing'), 'new_advice': rank.get('new_advice')}
    b['adapter_errors'] = (b.get('adapter_errors') or []) + errs
    return b, errs


if __name__ == '__main__':
    f = ROOT / 'plans' / 'brain.json'; b = json.load(open(f))
    b, errs = apply(b, yaml.safe_load(open(ROOT / 'brain' / 'review.yaml')) or {}, json.load(open(ROOT / 'model' / 'guidance.json')))
    if '--check' not in sys.argv: json.dump(b, open(f, 'w'), indent=1)
    print('review:', ', '.join(b['review']['systems']) or 'none live', '| errors:', errs or 'none')
    sys.exit(1 if errs and '--check' in sys.argv else 0)
