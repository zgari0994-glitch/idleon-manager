"""Main goal by impact (A: Zack 2026-12-21, queue 105, his words in decisions.md T267b):
"the main goal should be what the biggest thing holding progression back is", not the rating ranked furthest back,
not Spelunking by default "unless it is the biggest need", and it must name the real lever ("it's all encompassing").

Every candidate move gets: system, action, lever, gain (number + stat + character where code has one), doable_now.
Levers: buy now (currency owned >= next cost) | farm <currency> (short by N) | beat <boss> | acquire (cost not in data) | unknown.
Gain sources (code only, never hand math):
  - upgrade engine results/corgan/upgrades.json (daily runner): +1 level re-scored per character, gain % per stat.
  - unlock text from the save (Spelunking lore boss descriptions); a % is used only when the text states one.
  - AutoReview tier targets matched to an upgrade row by name (lever + tier step; the tier is not itself a gain).
Ranking (my read, labeled on the card until Zack tunes it):
  1. only moves doable now with a measured gain can be the main goal;
  2. measured gain = gain % on a progression stat (PROG_STATS) for the character it applies to;
  3. biggest gain % wins; different stats are not truly comparable, so the pick says which stat it used.
No measured doable move -> no pick from here; goalpick falls back to the old need score, labeled.
"""
import json, re
from pathlib import Path
from tbhelp import ROOT, SNAP

PROG_STATS = ['damage', 'credited-kills-per-hour', 'drop-rate', 'class-exp-per-hour', 'skill-efficiency']
NICK = {'Autiszemo': 'Zemo', 'Autistocat': 'Cat', 'Autisticles': 'Ticles', 'Autistastic': 'Tastic', 'Autistabish': 'Bish',
        'Autistacular': 'Tacular', 'Autistotle': 'Totle', 'Autistomatic': 'Matic', 'Autistronaut': 'Naut',
        'Autistopher': 'Topher', 'Autistachio': 'Tachio'}
RES = ROOT / 'results' / 'corgan'


def _f(x):
    try: return float(x)
    except Exception: return None


def _lever(row):
    if row.get('affordable') is True or row.get('has_money') is True: return 'buy now', True
    if row.get('has_money') is False: return f"farm {row.get('cost_currency') or 'currency'}", False
    cost, own = _f(row.get('next_cost') if row.get('next_cost') is not None else row.get('cost')), _f(row.get('owned'))
    cur = row.get('cost_currency') or 'currency'
    if cost is not None and own is not None:
        if own >= cost: return 'buy now', True
        return f"farm {cur} (short {cost - own:,.0f} of {cost:,.0f})", False
    if row.get('affordable') is False: return f"farm {cur}", False
    return f"acquire ({cur})", None


def upgrade_moves():
    p = RES / 'upgrades.json'
    if not p.exists(): return [], None
    o = json.load(open(p)); out = []
    for sk, t in (o.get('systems') or {}).items():
        rows = {r['key']: r for r in (t.get('rows') or []) if 'key' in r}
        best = {}
        for c in t.get('characters') or []:
            for s in c.get('stats') or []:
                for r in s.get('ranked_by_gain_per_cost') or []:
                    g = _f(r.get('gain_pct'))
                    if g is None or g <= 0: continue
                    k = (r['key'], s['stat'])
                    if k not in best or g > best[k]['gain_pct']:
                        best[k] = {'gain_pct': g, 'stat': s['stat'], 'char': NICK.get(c['name'], c['name']), 'name': r['name'], 'to': r.get('to')}
        for (key, stat), b in best.items():
            row = rows.get(key, {}); lev, now = _lever({**row, 'cost': row.get('cost'), 'cost_currency': row.get('cost_currency') or t.get('currency')})
            out.append({'system': sk, 'action': f"{b['name']}" + (f" to {b['to']}" if b.get('to') else ''), 'lever': lev, 'doable_now': now,
                        'gain_pct': round(b['gain_pct'], 3), 'stat': stat, 'char': b['char'], 'source': 'upgrade engine'})
    return out, o.get('snapshot')


def tesseract_moves():
    """AutoReview Tesseract tier targets -> buy now / farm tachyons (lever only; gain = the upgrade's own effect)."""
    p = ROOT / 'model' / 'tesseract.json'
    if not p.exists(): return []
    t = json.load(open(p)); ups = {u['name']: u for u in t.get('upgrades') or []}; bal = t.get('balance') or {}
    out, seen = [], set()
    for a in t.get('ar') or []:
        u = ups.get(a.get('label'))
        if not u or a['label'] in seen or not str(a.get('goal', '')).isdigit(): continue
        if u['level'] >= int(a['goal']): continue
        if u.get('unlocked') is False:
            out.append({'system': 'tesseract', 'action': f"{u['name']} (locked until {u.get('unlock_at')} total upgrades, you have {t.get('total')})", 'lever': 'buy other Tesseract upgrades first',
                        'doable_now': False, 'gain_pct': None, 'stat': None, 'char': 'Cat', 'gain': 'locked', 'source': 'tesseract.json'}); seen.add(a['label']); continue
        seen.add(a['label'])
        have, cost = bal.get(u['currency']) or 0, u.get('cost') or 0
        lev = 'buy now' if have >= cost else f"farm {u['currency']} tachyons on Cat (AFK as Arcane Cultist; short {cost - have:,.0f})"
        out.append({'system': 'tesseract', 'action': f"{u['name']} {u['level']} -> {u['level'] + 1} (toward {a['tab'].replace('To reach ', '')}, needs {a['goal']})",
                    'lever': lev, 'doable_now': have >= cost, 'gain_pct': None, 'stat': None, 'char': 'Cat',
                    'gain': f"next level costs {cost:,.0f} {u['currency']}, you have {have:,.0f}; gain of the level itself not measured", 'source': 'tesseract.json'})
    return out


def spelunk_moves():
    try:
        from data import load
        S = load().system('spelunk'); b = S['loreBosses']
    except Exception: return []
    nxt = next((i for i, x in enumerate(b) if str(x.get('defeated')) != 'True'), None)
    if nxt is None: return []
    txt = b[nxt]['description'].replace('_', ' ').replace(' @ ', '; ')
    pct = [float(x) for x in re.findall(r'\+([\d.]+)%', txt)]
    return [{'system': 'spelunking', 'action': f"beat lore boss {nxt + 1} (cave {nxt + 1}, depth {b[nxt].get('foundAt')})", 'lever': f"beat lore boss {nxt + 1}",
             'doable_now': True, 'gain_pct': None, 'stat': None, 'char': 'Matic', 'gain': f"unlocks: {txt}" + (' (stated % is per item, not a power gain)' if pct else ''),
             'source': 'save (spelunk lore bosses)'}]


def build():
    ups, usnap = upgrade_moves()
    moves = ups + tesseract_moves() + spelunk_moves()
    measured = [m for m in moves if m['doable_now'] is True and m['gain_pct'] and m['stat'] in PROG_STATS]
    measured.sort(key=lambda m: -m['gain_pct'])
    blocked = sorted([m for m in moves if m['doable_now'] is not True and m['gain_pct'] and m['stat'] in PROG_STATS], key=lambda m: -m['gain_pct'])[:10]
    unmeasured = [m for m in moves if m['gain_pct'] is None]
    out = {'snapshot': SNAP.name, 'upgrades_snapshot': usnap, 'rule': 'biggest measured gain doable now (my read on cross-stat compare)',
           'pick': measured[0] if measured else None, 'top': measured[:10], 'biggest_not_doable_now': blocked, 'gain_unknown': unmeasured[:20]}
    json.dump(out, open(ROOT / 'model' / 'mainpick.json', 'w'), indent=1)
    return out


def text(m):
    g = f"+{m['gain_pct']:g}% {m['stat']} on {m['char']}" if m.get('gain_pct') else (m.get('gain') or 'gain unknown')
    return f"{m['system']}: {m['action']} [{m['lever']}] {g}"


if __name__ == '__main__':
    o = build()
    print('PICK:', text(o['pick']) if o['pick'] else None)
    for m in o['top'][:5]: print(' ', text(m))
    print('not doable now:'); [print(' ', text(m)) for m in o['biggest_not_doable_now'][:5]]
    print('gain unknown:'); [print(' ', text(m)) for m in o['gain_unknown'][:6]]
