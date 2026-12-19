"""Obols retool/upgrade calc (queue 30 a, T220). Spec: Obols LOCKED T183 (Spec-W2-wip.md).

Reads every board obol (11 personal boards + family) through model/data.py and says, per obol,
how far its current reroll is from the best roll for that slot and the odds of hitting it.

Sourced (idleon.wiki Obols page, T219):
  retool = 2 independent rolls, same stat twice = one stat.
  stat pick odds: STR/AGI/WIS 20% circle/square, 18.2% hex/sparkle; LUK 13.3% / 12.1%;
  Weapon Power 0% / 9.09%; misc bonus 26.7% (1 bonus) circle/square.
  ranges: base stats -1 to +(1 + tier), WP and misc -1 to +1. Tier Bronze 0 .. Hyper 5.
  upgrade = 2 identical obols; success Bronze 25%, Silver 20%, Gold 16.7%, Platinum 14.3%, Dementia 12.5%.
My read (labelled on every line that uses it):
  - value inside a range is uniform (wiki gives the range, not the spread).
  - hex/sparkle misc odds = what is left after the sourced stats (24.2%).
  - best roll for a drop-rate obol = misc (drop rate) +1 and LUK at max; other obols = misc +1 and
    the obol's own biggest base stat at max. The stat engine prices it in % later (0.1% bar not applied here).
  - board upgrades only keep the slot shape Bronze -> Silver (Silver -> Gold changes circle to square).
Kruk / Lava (molten) have no tier in the wiki table: range shown as unsourced, no odds.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import load, DataMissing  # noqa: E402

TIERS = {'Bronze': 0, 'Silver': 1, 'Gold': 2, 'Platinum': 3, 'Pink': 4, 'Hyper': 5}
TIER_NAME = {0: 'bronze', 1: 'silver', 2: 'gold', 3: 'platinum', 4: 'dementia', 5: 'hyper'}
UPGRADE_OK = {0: .25, 1: .20, 2: 1 / 6, 3: 1 / 7, 4: .125}
PICK = {  # shape group -> stat pick odds per roll (sourced, misc on hex/sparkle = my read remainder)
    'small': {'STR': .20, 'AGI': .20, 'WIS': .20, 'LUK': .133, 'Weapon_Power': 0.0, 'misc': .267},
    'big': {'STR': .182, 'AGI': .182, 'WIS': .182, 'LUK': .121, 'Weapon_Power': .0909, 'misc': .242},
}
BASE = ('STR', 'AGI', 'WIS', 'LUK')
NICK = {'Autiszemo': 'Zemo', 'Autistocat': 'Cat', 'Autisticles': 'Ticles', 'Autistastic': 'Tastic',
        'Autisbish': 'Bish', 'Autistacular': 'Tacular', 'Autistotle': 'Totle', 'Autismatic': 'Matic',
        'Autisnaut': 'Naut', 'Autistopher': 'Topher', 'Autistachio': 'Tachio'}


def tier(raw):
    m = re.match(r'Obol(Bronze|Silver|Gold|Platinum|Pink|Hyper)', raw or '')
    return TIERS[m.group(1)] if m else None


def pretty(o):
    return (o.get('displayName') or o.get('rawName') or '?').replace('_', ' ')


def _deltas(o):
    out = {}
    for ch in o.get('changes') or []:
        for k, v in ch.items():
            out['misc' if k.startswith('UQ') else k] = v
    return out


def best_roll(o, t):
    """(base stat to max, its max, misc max or None). Base stats before reroll = value - delta."""
    d = _deltas(o)
    has_misc = bool(o.get('UQ1txt'))
    if 'DROP_RATE' in str(o.get('UQ1txt')):
        stat = 'LUK'
    else:
        stat = max(BASE, key=lambda s: (o.get(s) or 0) - d.get(s, 0))
    smax = None if t is None else 1 + t
    return stat, smax, (1 if has_misc else None)


def odds(o, t, stat, smax, mmax):
    """Chance one retool lands the best roll (my read: uniform value inside each range)."""
    if t is None:
        return None
    g = PICK['small' if (o.get('shape') in ('Circle', 'Square')) else 'big']
    p_stat = g[stat] * (1 / (smax + 2))          # values -1..smax inclusive
    if mmax is None:
        return 1 - (1 - p_stat) ** 2
    p_misc = g['misc'] * (1 / 3)                  # values -1..+1
    return 2 * p_stat * p_misc


def check(o, where, D_storage):
    t = tier(o.get('rawName'))
    d = _deltas(o)
    stat, smax, mmax = best_roll(o, t)
    gaps = []
    if mmax is not None and d.get('misc', 0) < mmax:
        gaps.append(f"+{mmax - d.get('misc', 0)} {str(o.get('UQ1txt')).replace('_', ' ').strip()}")
    if smax is not None and d.get(stat, 0) < smax:
        gaps.append(f"+{smax - d.get(stat, 0)} {stat}")
    row = {'where': where, 'obol': pretty(o), 'raw': o.get('rawName'), 'tier': TIER_NAME.get(t, 'special'),
           'current': d, 'target': {stat: smax, 'misc': mmax}, 'gap': gaps, 'retool_odds': None,
           'tries': None, 'upgrade': None}
    if t is None:
        row['note'] = 'retool range unsourced for this obol (no tier in the wiki table)'
        if mmax is not None and d.get('misc', 0) < mmax:
            row['gap'] = gaps
        return row
    p = odds(o, t, stat, smax, mmax)
    if gaps and p:
        row['retool_odds'], row['tries'] = p, round(1 / p)
    if t == 0:
        copies = D_storage.count(o.get('rawName'))
        row['upgrade'] = {'to': 'silver', 'copies_in_storage': copies, 'success': UPGRADE_OK[0],
                          'ready': copies >= 1}
    return row


def build(D=None):
    D = D or load()
    storage = [x for tab in D.get('account.obols.inventory') for x in tab
               if isinstance(x, str) and x.startswith('Obol')]
    rows = []
    for c in D.characters:
        nick = NICK.get(c.get('name'), c.get('name'))
        board = (c.get('obols') or {}).get('list')
        if not board:
            raise DataMissing(f"{c.get('name')}: obols.list empty ({D.stamp})")
        rows += [check(o, nick, storage) for o in board if o.get('rawName', '').startswith('Obol')]
    rows += [check(o, 'Family', storage) for o in D.get('account.obols.list')
             if o.get('rawName', '').startswith('Obol')]
    return {'save': D.stamp, 'age_hours': D.age_hours, 'rows': rows}


def card_lines(res, who):
    """Plain lines for one card ('Family' -> Global). Retool lines only where a gap exists."""
    groups = {}
    for r in res['rows']:
        if r['where'] != who or not r['gap']:
            continue
        g = groups.setdefault((r['obol'], tuple(r['gap'])), {'n': 0, 'r': r})
        g['n'] += 1
    out = []
    for (name, gap), g in groups.items():
        r, n = g['r'], g['n']
        what = f"{n}x {name}" if n > 1 else name
        if r['tries']:
            out.append(f"Retool {what}: {' and '.join(gap)} still open (about 1 in {r['tries']} retools for the best roll, my read on the spread)")
        else:
            out.append(f"Retool {what}: {' and '.join(gap)} still open ({r.get('note', '')})")
        if r['upgrade'] and r['upgrade']['ready']:
            out.append(f"Upgrade {what} to silver: copy in storage, 25% per try")
    return out


if __name__ == '__main__':
    res = build()
    print(f"save {res['save']}, {res['age_hours']:.1f}h old" if res['age_hours'] else f"save {res['save']}")
    whos = list(NICK.values()) + ['Family']
    for w in whos:
        ls = card_lines(res, w)
        n = sum(1 for r in res['rows'] if r['where'] == w)
        print(f"\n## {w} ({n} obols, {len(ls)} lines)")
        for line in ls:
            print(' -', line)
