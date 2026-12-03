"""Active plan block (Zack 2026-11-19; v2 2026-11-27, model-driven).
Overnight = decided in the moment from the latest save (Zack 2026-11-29: no standing plans): longest active task that fills the night.
Tonight / morning = top Task Scores (model/score.py). Owners come from jobs.yaml (score.owner_of), never hardcoded here."""
import json
from tbhelp import ROOT


def build():
    import score as S
    T = S.tasks()
    top3 = {x['section'] for x in S.needs()[:3]}
    row = lambda t: {'who': t['owner'], 'do': f"{t['task']} (score {t['score']})", 'src': t['src'], 'need': int(t.get('section') in top3), 'section': t.get('section', '')}
    mor = sorted([t for t in T if t.get('slot') == 'morning'], key=lambda t: -t['score'])[:6]
    ov = [row(t) for t in sorted([t for t in T if t.get('slot') != 'morning' and t.get('minutes', 30) >= 240], key=lambda t: -t['score'])[:2]]
    ton = sorted([t for t in T if t.get('slot') != 'morning' and not str(t['id']).startswith('need:') and t.get('minutes', 30) < 240], key=lambda t: -t['score'])[:5]
    o = {'overnight': ov, 'tonight': [row(t) for t in ton], 'morning': [row(t) for t in mor], 'needs': [x['section'] for x in S.needs()[:3]]}
    json.dump(o, open(ROOT / 'model' / 'active.json', 'w'), indent=1)
    return o


def lines(o):
    f = lambda c: f"{c['who']}: {c['do']}" + (' (biggest-need system)' if c['need'] else '') + f" [{c['src']}]"
    L = ['ACTIVE PLAN']
    L.append('Overnight on the PC (pick one):'); L += [f"  {i + 1}. {f(c)}" for i, c in enumerate(o['overnight'])]
    L.append('Active play tonight (do as many as you like, best first):'); L += [f"  {i + 1}. {f(c)}" for i, c in enumerate(o['tonight'])]
    L.append('Morning, game up while at work:'); L += [f"  - {f(c)}" for c in o['morning']]
    return L


if __name__ == '__main__':
    print('\n'.join(lines(build())))
