"""Whole-account ranking against creator targets (T273, A: Zack 2026-12-22). Runs every pull, before model/review.py.
score = weight x average gap to the creator target (brain/targets.yaml). Free: no Claude call, just the save and the tagged videos.
Also lists advice from videos tagged since the last time Claude read a system (brain/targets_seen.json), so stale calls show up.
python3 model/account_rank.py          | --seen marks every video tagged so far as read (run after updating targets/reviews)"""
import json, sys
from pathlib import Path
import yaml
from data import load
ROOT = Path(__file__).resolve().parent.parent
SEEN = ROOT / 'brain' / 'targets_seen.json'
TELLS = ('priority', 'target', 'threshold', 'skip', 'warning', 'meta_change')
avg = lambda xs: sum(xs) / len(xs)


def readers(D):
    A = lambda p: D.get('account.' + p)
    cav = lambda n: A('hole.caverns.' + n)
    stat = lambda n: next(s['level'] for s in A('statues') if s['name'] == n)
    def bub():
        e = [(z.get('level') or 0) / ((z.get('level') or 0) + z['x2']) for y in A('alchemy.bubbles').values() for z in y if 'decay' in str(z.get('func')).lower() and z['bubbleName'] != 'BUBBLE']   # BUBBLE = placeholder, not in the game yet
        return 100 * sum(x >= .7 for x in e) / len(e)
    v13 = lambda: 100 * avg([(v.get('level') or 0) >= 13 for v in A('alchemy.vials')])
    return {'hole_layers': lambda: avg([cav(n)['layer'] for n in ('motherlode', 'theHive', 'evertree')]),
            'monument_hours': lambda: avg([cav(n)['hours'] for n in ('bravery', 'justice', 'wisdom')]),
            'opals': lambda: sum(v['opalInvested'] if 'opalInvested' in v else v['opalsInvested'] for v in A('hole.villagers')),
            'endless': lambda: A('summoning.highestEndlessLevel'), 'bubbles70': bub, 'vials13': v13,
            'lunarite': lambda: D.get('account.oreMunchers')['munchers'][1]['rank'], 'dragon': lambda: stat('DRAGON'), 'feisty': lambda: stat('FEASTY'),
            'stamps': lambda: sum(i.get('level') or 0 for c in A('stamps').values() for i in c), 'ninja_mastery': lambda: A('sneaking.ninjaMastery'),
            'god_rank': lambda: A('divinity.godRank'), 'glimbo': lambda: A('minehead.glimboTotalTrades'), 'greenstacks': lambda: A('looty.greenStackedCount'),
            'tesseract': lambda: A('tesseract.totalUpgradeLevels'), 'grimoire': lambda: A('grimoire.totalUpgradeLevels'),
            'no_escape': lambda: A('spelunking.chapters')[3][3]['level'], 'lore_pow': lambda: A('spelunking.chapters')[1][2]['progression'] or 0, 'lore_amber': lambda: A('spelunking.chapters')[1][3]['progression'] or 0,
            'cook_mastery': lambda: json.load(open(ROOT / 'results' / 'corgan' / 'cooking.json'))['mastery']['masteryLevel'], 'crops': lambda: A('farming.cropsFound'),
            'shiny_avg': lambda: avg([min(14, p['shinyLevel']) for w in A('breeding.pets') for p in w]), 'glunko': lambda: next(x['kills'] for x in json.load(open(ROOT / 'results' / 'corgan' / 'deathnote.json'))['minibosses'] if x['raw'] == 'slimeB'),
            'td_waves': lambda: avg([t['maxWave'] for t in A('totems')])}


def build():
    D = load(); R = readers(D); T = yaml.safe_load(open(ROOT / 'brain' / 'targets.yaml'))['targets']
    G = json.load(open(ROOT / 'model' / 'guidance.json')); seen = set(json.load(open(SEEN))) if SEEN.exists() else set()
    rows, missing = [], []
    for t in T:
        parts = []
        for p in t['parts']:
            try: v = float(R[p['value']]())
            except Exception as e: missing.append(f"{t['system']}: {p['label']} ({type(e).__name__})"); continue
            parts.append({'label': p['label'], 'now': round(v), 'target': p['target'], 'gap': max(0, 1 - v / p['target'])})
        if parts:
            rows.append({'system': t['system'], 'score': round(t['weight'] * avg([p['gap'] for p in parts]), 2), 'weight': t['weight'], 'parts': parts, 'why': t['why'], 'cites': t['cites']})
    rows.sort(key=lambda r: -r['score'])
    new = {}
    for t in T:
        c = [x for x in G.get(t['slug'], []) if x['vid'] not in seen and x['type'] in TELLS]
        if c: new[t['system']] = [f"{x['who']} {x['date']}: {x['say']}" for x in c[:5]]
    return {'snapshot': D.stamp, 'ranking': rows, 'missing': missing, 'new_advice': new}


if __name__ == '__main__':
    if '--seen' in sys.argv:
        G = json.load(open(ROOT / 'model' / 'guidance.json')); SEEN.write_text(json.dumps(sorted({x['vid'] for v in G.values() for x in v})))
    o = build(); (ROOT / 'model' / 'account_rank.json').write_text(json.dumps(o, indent=1))
    for i, r in enumerate(o['ranking'], 1): print(i, r['system'], r['score'], '; '.join(f"{p['label']} {p['now']}/{p['target']}" for p in r['parts']))
    print('missing:', o['missing'] or 'none', '| new advice:', list(o['new_advice']) or 'none')
