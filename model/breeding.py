"""Breeding planner: upgrade buys ranked for DNA efficiency, territory spice -> Cooking, eggs, shiny targets, Menagerie prereqs
-> Autistacular's Breeding block.

Inputs: data.py (Toolbox parser), review.json.gz (AutoReview Breeding).
GAP: Mobs tab was read with a filter on (fence only); per-pet shiny levels come from AutoReview until the reader clears filters.
"""
import gzip, json, re
from pathlib import Path
import spend

ROOT = Path(__file__).resolve().parent.parent
SNAP = ROOT / 'snapshots' / (ROOT / 'snapshots' / 'LATEST').read_text().strip()
# T208: no hand weights. Only creator-sourced order: Pulse 2026-10 "priority one is faster shinies" = Grand Martial of Shinytown first.
# Everything else is a cost list (cheapest first), never a made-up rank. Rows come from upgrades.json pet_upgrades (runner 04dfdfe) when present.
SOURCED = ['Grand Martial of Shinytown']
NOSTAT = {'Shattershell Iteration', 'Gene Splicing', 'Overwhelmed Golden Egg', 'Failsafe Restitution Cloud', 'Rarity of the Egg'}   # chance/cost effects, not a stat %
NOTE = {'Grand Martial of Shinytown': 'Pulse 2026-10: faster shinies is priority one', 'Gene Splicing': 'only helps unlock new mob types',
        'Overwhelmed Golden Egg': 'new mob chance only', 'Failsafe Restitution Cloud': 'new/shiny mob chance'}


def _n(s):
    s = s.replace(',', '').strip()
    m = re.match(r'([\d.]+)(?:e\+?(\d+))?\s*(QQ|Q|[KMBT])?$', s)
    if not m: return None
    v = float(m.group(1)) * (10 ** int(m.group(2)) if m.group(2) else 1)
    return v * {None: 1, 'K': 1e3, 'M': 1e6, 'B': 1e9, 'T': 1e12, 'Q': 1e15, 'QQ': 1e18}[m.group(3)]


def build():
    # Zack 2026-11-25: Toolbox parser numbers (model/data.py); costs = Toolbox page formulas (BreedingUpgrades.jsx)
    from data import load
    B = load().system('breeding')
    dna = B['deadCells']; ups, opts = [], []
    for u in B['petUpgrades']:
        name = str(u['name']).split('}')[0].replace('_', ' ').strip()
        if not name or name == 'No Upgrade Selected' or name == 'Filler': continue
        lv, mx = u['level'], u['maxLevel']
        cell = u['baseMatCost'] * (1 + lv) * u['costMatScale'] ** lv
        food = u['baseCost'] * (1 + lv) * u['costScale'] ** lv
        eff = str(u.get('boostEffect', '')).replace('_', ' ')
        ups.append({'name': name, 'lv': lv, 'max': mx, 'maxed': lv >= mx, 'effect': eff, 'have': dna, 'cost': cell, 'meal_cost': food})
        if lv >= mx: continue
        opts.append({'item': f"{name} {lv}/{mx}", 'currency': 'DNA', 'balance': dna, 'cost': cell, 'gain_pct': None,
                     'stat': eff, 'note': NOTE.get(name, '')})
    pu = _pet_upgrades()
    if pu is not None:                                     # engine rows win (same Toolbox formula, checked vs the save)
        dna = pu['dead_dna']; opts = [{'item': f"{r['name']} {r['level']}/{r['max_level']}", 'currency': 'DNA', 'balance': dna, 'cost': r['cost'],
                                       'gain_pct': None, 'stat': r['effect'], 'note': NOTE.get(r['name'], '')} for r in pu['open']]
    ranked = spend.rank(opts)['DNA'] if opts else []
    ranked.sort(key=lambda x: (0 if any(x['item'].startswith(s) for s in SOURCED) else 1, x['cost'] or 0))
    terr = []
    eggs = (sum(1 for e in B['eggs'] if e), int(B['eggCapacity']))
    tpe = f"{B['timeToNextEgg'] / 3600:.1f}h" if B.get('timeToNextEgg') else None
    fence = None
    wave = B.get('maxArenaLevel')
    # AutoReview shiny targets: fastest days-to-level per bonus
    r = json.load(gzip.open(SNAP / 'review.json.gz')); shiny = []
    for w in r['worlds']:
        for s in (w.get('sections') or []):
            if s.get('name') != 'Breeding': continue
            for gp in s['groups']:
                if not gp['name'].startswith('Level Shinies'): continue
                for it in gp['items']:
                    for x in it.get('items', []):
                        m = re.match(r'(.+?): (.+?)([\d,.]+) base days to level', x['label'])
                        if m: shiny.append({'bonus': m.group(1), 'pet': m.group(2), 'days': float(m.group(3).replace(',', '')), 'cur': x['cur'], 'goal': x['goal'], 'tier': it.get('tab', '')})
    shiny.sort(key=lambda x: x['days'])
    out = {'snapshot': SNAP.name, 'upgrades': ups, 'rank': ranked, 'territory': terr, 'eggs': eggs, 'dna': dna,
           'time_per_egg': tpe, 'fence': fence, 'wave': wave, 'shiny_targets': shiny}
    json.dump(out, open(ROOT / 'model' / 'breeding.json', 'w'), indent=1)
    return out


def _pet_upgrades():
    try:
        s = json.load(open(ROOT / 'results' / 'corgan' / 'upgrades.json'))['systems']['pet_upgrades']
    except (OSError, KeyError):
        return None
    op = [r for r in (s.get('rows') or []) + (s.get('no_stat_effect') or []) if r['level'] < (r.get('max_level') or 0)
          and r['name'] != 'No Upgrade Selected']
    return {'dead_dna': s.get('dead_dna') or 0, 'open': op}


def card_lines(o):
    L = []
    # Zack 2026-11-21: sourced order beats my math. T208: rank is GM first, then cost list (no weights).
    rk = [x for x in o['rank'] if x['afford']]
    if rk and rk[0]['item'].startswith('Grand'):
        rest = [x['item'] for x in rk[1:3]]
        L.append("TOP: spend Dead DNA on Grand Martial of Shinytown first (faster shiny levels; Pulse: faster shinies are priority one)"
                 + (f". Other buys, cheapest first (no creator order): {', '.join(rest)}." if rest else "."))
    elif rk:
        L.append(f"Dead DNA buys, cheapest first (no creator order): {', '.join(x['item'] for x in rk[:3])}.")
    claim = sum(t['claim'] for t in o['territory'])
    if claim: L.append(f"Claim {claim:,} territory spice. It pays for kitchen upgrades on Autiszemo.")
    if o['eggs'] and o['eggs'][0] == o['eggs'][1]: L.append('Eggs are full. Pulse: keep clicking them past full to level them.')
    if o['fence']:
        n, lv, mx, cnt, days, nxt = o['fence']
        L.append(f"Fence: {n} at shiny level {lv} of {mx}, next level in {nxt}. Stick to one type at a time.")
    if o['shiny_targets']: L.append('Quickest shiny goals: ' + ', '.join(f"{x['pet']} for {x['bonus'].lower()}" for x in o['shiny_targets'][:3]) + '.')
    L.append('The Crucible (big cooking speed) opens through the Menagerie on Autisticles.')
    return L


def routed(o):
    return {'Autisticles': ['Breeding (Tacular): Luminous Menagerie unlocks the Crucible (10x/20x cooking speed waves) and Shiny OverLVs (unlock 12)']}


if __name__ == '__main__':
    o = build()
    for l in card_lines(o): print(l)
