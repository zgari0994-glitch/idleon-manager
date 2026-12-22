"""Claude's review step (T271, A: Zack 2026-12-21): pull > optimizers > review > cards.
Decisions live in brain/review.yaml (written by Claude after reading the system pages). This applies them to plans/brain.json
on every pull, for free: numbers in a decision come from its calculator, so they stay live. Anything without a live decision
is marked "not reviewed yet". A decision ends when its `until` stops being true; then the raw optimizer lines come back.
A broken decision never hides anything: raw lines stay and the card page says what broke.
Run after model/brain.py, before model/cards_new.py: python3 model/review.py   |   check only: python3 model/review.py --check"""
import importlib, json, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent


def cited(c, G):
    """Every creator cite must match a real tagged claim (video + time)."""
    vid, t = c.split(' ')[:2]
    return any(x['vid'] == vid and (x['t'] or '-') == t for v in G.values() for x in v)


def apply(b, D, G):
    errs, done = [], {}
    cards = b['cards']; main = parks = False
    for d in D.get('decisions') or []:
        name = d['system']
        try:
            calc = importlib.import_module(d['calc']).build()
            (ROOT / 'model' / f"{d['calc']}.json").write_text(json.dumps(calc, indent=1))
            if any(calc.get(k) != v for k, v in (d.get('until_changes') or {}).items()):
                b.setdefault('review_ended', []).append(f"{name}: {d['ends']}"); continue
            bad = [c for c in d.get('cites') or [] if not cited(c, G)]
            if bad: raise ValueError(f'creator cite not found: {bad}')
            new = []
            for i, l in enumerate(d['lines']):
                if l.get('needs') and not calc.get(l['needs']): continue      # e.g. no payable trade in the list
                if not l.get('why'): raise ValueError('a line has no reason')
                if l['who'] not in cards: raise ValueError(f"no card for {l['who']}")
                new.append({'who': l['who'], 'system': name, 'text': f"{name}: " + l['text'].format(**calc), 'why': l['why'].format(**calc),
                            'tier': 1, 'rank': i, 'src': d.get('replaces_src') or f'review:{name}', 'save_utc': calc.get('save_utc'), 'need': 0, 'goal': d.get('goal'),
                            'age_h': 0, 'reviewed': d['reviewed_save']})
        except Exception as e:
            errs.append(f"{name} review ({type(e).__name__}: {str(e)[:120]}), raw optimizer lines shown instead"); continue
        for c in cards.values():
            c['actions'] = [a for a in c.get('actions') or [] if a.get('src') != (d.get('replaces_src') or f'review:{name}') or a.get('system') != name]
        for a in reversed(new): cards[a['who']]['actions'].insert(0, a)
        if d.get('main_goal'):      # T272: the review's main goal replaces the scorer's pick; the old chain goes with it
            b['main_goal'] = {'section': name, 'why': d['main_goal'].format(**calc), 'reviewed': True}; b['chain'] = None; main = True
            for c in cards.values():
                for a in c['actions']: a.pop('main', None); a.pop('chain', None)
            for a in new: a['main'] = True
        if d.get('park'):
            for n, m in calc['maps'].items():
                cards[n]['park'] = {'text': f'Park AFK: {m}', 'why': (d['park']['team'] if n in calc['team'] else d['park']['rest']).format(**calc),
                                    'good_until': d['park'].get('until', '').format(**calc) if n in calc['team'] else '', 'reviewed': True}
            parks = True
        done[name] = {'save': d['reviewed_save'], 'verdict': d['verdict'], 'ends': d['ends']}
    b['review'] = {'systems': done, 'main_goal': main, 'parks': parks}
    b['adapter_errors'] = (b.get('adapter_errors') or []) + errs
    return b, errs


if __name__ == '__main__':
    f = ROOT / 'plans' / 'brain.json'; b = json.load(open(f))
    b, errs = apply(b, yaml.safe_load(open(ROOT / 'brain' / 'review.yaml')) or {}, json.load(open(ROOT / 'model' / 'guidance.json')))
    if '--check' not in sys.argv: json.dump(b, open(f, 'w'), indent=1)
    print('review:', ', '.join(b['review']['systems']) or 'none live', '| errors:', errs or 'none')
    sys.exit(1 if errs and '--check' in sys.argv else 0)
