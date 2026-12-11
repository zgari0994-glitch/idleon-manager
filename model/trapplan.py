"""Trapping plan (queue 65, A: Zack T132 "I approve the plan"). All lines go on Tacular's card: he sets every character's
traps from the W3 tab. No 'collect traps' lines (W3 automation collects, A: Zack T132).

Inputs: results/corgan/traps.json by_critter (corgan trapping.js, best box per critter x duration, rates per ONE trap)
+ live vial levels and critter counts from the parsed save (model/data.py).

Vial cost (confirmed T135, Toolbox vials.jsx): level L -> L+1 costs VIAL_COST[L] of the vial's critter.
Shinies (confirmed T137, corgan trapping.js trappingCollection): shiny chance per trap is capped at 1 (Math.min(1, chance)),
times rareQuantity. On this account every trap already hits the cap, so a trap gives ~1 shiny per collection whatever its
length: shiny/hr comes from collecting more often, not from longer boxes. The 20-min row's 3/hr is real, not a rounding bug.

Order (approved): non-shiny critter vial gaps first, then trapping level to the best trap quality, then shinies.
Within vials: ranked by hours to the next level at the account's live trap count (Zack T135: weigh time, not only value).
EXP-only switch reads trap mode from the save (T138); EXP-only traps excluded from counts, refinery stall check and
ballot / Meritocracy trapping flags (T139); critter-cost bubbles and critter crafts not on the Slab (T140).
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIAL_COST = [0, 100, 1e3, 2500, 1e4, 5e4, 1e5, 5e5, 1000001, 5e6, 25e6, 1e8, 1e9, 5e10]
VIAL_MAX = 13
ROYAL_LEVEL = 48       # Royal Traps = best placeable trap type (Toolbox shared-data traps 0-6); trapping level to equip
OWNER = 'Tacular'
BUBBLE_BAR = 1e8       # Zack T135: critter bubble levels past ~100M are covered by No Bubble Left Behind / atoms


def _rnd(n):
    n = float(n)
    for div, s in ((1e9, 'B'), (1e6, 'M'), (1e3, 'k')):
        if abs(n) >= div: return f"{n / div:.3g}{s}"
    return f"{n:.0f}"


def _dur(h):
    if h is None: return '?'
    if h >= 24 * 365: return f"{h / 24 / 365:.1f} years"
    if h >= 48: return f"{h / 24:.0f} days"
    if h >= 1: return f"{h:.0f}h"
    return f"{h * 60:.0f} min"


def _box(h):
    return f"{h * 60:.0f}-min" if h < 1 else f"{h:g}h"


def plan(d=None, traps=None):
    """Returns {'lines': [...], 'missing': [...], 'notes': [...]}; each line = dict(text, why, tier, kind)."""
    from model import data as _data
    d = d or _data.load()
    traps = traps or json.loads((ROOT / 'results/corgan/traps.json').read_text())
    chars = [c for c in traps.get('chars') or [] if not c.get('error')]
    missing = [] if chars else ['traps']
    lines, notes = [], []

    names = {}
    for c in chars:
        for o in c.get('options') or []: names[o['key']] = o['critter']

    # Trap mode from the save (Toolbox parsers/world-3/traps.ts: trapType = box 0 Cardboard..6 Royal, trapData =
    # shared-data traps row for that box + length; quantity 0 = EXP-only row). T138; T139: EXP-only traps catch no
    # critters, so they are left out of every placed count.
    try:
        live = d.get('account.traps') or []
    except Exception as e:
        live = []; missing.append(f'save traps: {e}')
    for c in chars:
        ci = c.get('ci')
        lt = live[ci] if isinstance(ci, int) and ci < len(live) else []
        for t, s_ in zip(c.get('saved_traps') or [], lt or []):
            td = s_.get('trapData') or {}
            t['box_type'] = s_.get('trapType')
            if td: t['exp_only'] = td.get('quantity') == 0

    # critter traps each character has out now (EXP-only excluded), and the box length he mostly uses
    placed = {c['name']: sum(1 for t in c.get('saved_traps') or [] if not t.get('exp_only')) for c in chars}
    lens = Counter(t.get('box_hours') for c in chars for t in c.get('saved_traps') or []
                   if t.get('box_hours') and not t.get('exp_only'))
    usual = lens.most_common(1)[0][0] if lens else 40

    def row(c, key, hours):
        rows = (c.get('by_critter') or {}).get(key) or []
        return next((r for r in rows if abs(r[0] - hours) < 0.02), None)

    def acct_rate(key, hours, col):
        tot, who = 0.0, []
        for c in chars:
            r = row(c, key, hours)
            if r and r[col] and placed.get(c['name']):
                tot += r[col] * placed[c['name']]; who.append(c['name'])
        return tot, who

    def fastest(key, col):
        hs = sorted({r[0] for c in chars for r in (c.get('by_critter') or {}).get(key) or []})
        best = max(((acct_rate(key, h, col)[0], h) for h in hs), default=(0, None))
        return best

    # ---- 1. critter vial gaps ----
    try:
        vials = d.get('account.alchemy.vials')
    except Exception as e:
        vials = []; missing.append(f'vials: {e}')
    gaps = []
    for v in vials:
        req = ((v.get('itemReq') or [{}])[0]).get('rawName') or ''
        lv = v.get('level') or 0
        if not req.startswith('Critter') or lv >= VIAL_MAX or lv <= 0: continue
        shiny = req.endswith('A')
        key = req[:-1] if shiny else req
        need = VIAL_COST[lv]
        have = d.item_count(req)
        short = max(0, need - have)
        col = 4 if shiny else 2
        r_usual, _ = acct_rate(key, usual, col)
        r_fast, h_fast = fastest(key, col)
        crit = ('shiny ' if shiny else '') + names.get(key, key)
        vname = (v.get('name') or '').replace('_', ' ').title()
        gaps.append(dict(vial=vname, lv=lv, crit=crit, key=key, shiny=shiny, need=need, have=have, short=short,
                         h_usual=(short / r_usual) if r_usual else None, h_fast=(short / r_fast) if r_fast else None,
                         fast_box=h_fast))
    ready = [g for g in gaps if g['short'] == 0]
    for g in ready:
        lines.append(dict(kind='vial', tier=1,
                          text=f"Level {g['vial']} {g['lv']} -> {g['lv'] + 1} now (W2 alchemy)",
                          why=f"you hold {_rnd(g['have'])} {g['crit']}, it needs {_rnd(g['need'])}"))
    todo = sorted((g for g in gaps if g['short'] > 0), key=lambda g: (g['shiny'], g['h_usual'] or 9e99))
    for g in todo:
        if g['h_usual'] is None:
            notes.append(f"{g['vial']}: no trap rate for {g['crit']} in traps.json"); continue
        fast = (f"; {_box(g['fast_box'])} boxes on every trap: {_dur(g['h_fast'])}"
                if g['fast_box'] and g['fast_box'] != usual and g['h_fast'] and g['h_fast'] < g['h_usual'] * 0.8 else '')
        # a trap pays only when its box ends: whole boxes, never less than one box length
        n_all = sum(placed.values())
        per_box = (g['short'] / g['h_usual']) * usual / n_all  # one trap, one box
        boxes = -(-g['short'] // (per_box * n_all))
        if boxes <= 1:
            nt = int(-(-g['short'] // per_box))
            text = f"Put {nt} trap{'s' * (nt > 1)} on {g['crit']} ({_box(usual)}) for {g['vial']} {g['lv']} -> {g['lv'] + 1}"
            why = f"needs {_rnd(g['short'])} more, one {_box(usual)} box of {nt} covers it"
            tier = 2
        else:
            hrs = boxes * usual
            if g['fast_box'] and g['fast_box'] < usual and g['h_fast']:
                fb = g['fast_box']; hf = max(fb, -(-g['h_fast'] // fb) * fb)
                fast = f"; {_box(fb)} boxes: {_dur(hf)} (re-placed by hand)" if hf < hrs * 0.8 else ''
            else:
                fast = ''
            text = f"Traps for {g['vial']} {g['lv']} -> {g['lv'] + 1}: {_rnd(g['short'])} more {g['crit']}"
            why = f"all {n_all} traps on it at {_box(usual)}: {_dur(hrs)}{fast}"
            tier = 3 if g['shiny'] or hrs > 24 * 90 else 2
        lines.append(dict(kind='vial', tier=tier, text=text, why=why))

    # ---- 2. trapping level to the best trap quality ----
    low = [c for c in chars if (c.get('trapping_level') or 0) < ROYAL_LEVEL]
    for c in low:
        lines.append(dict(kind='level', tier=2,
                          text=f"{c['name']}: EXP traps until trapping {ROYAL_LEVEL} (now {c['trapping_level']})",
                          why="Royal Traps unlock there, the best critter box"))
    # EXP-only traps on a character already past the bar -> switch line (trap mode annotated above, T138).
    for c in chars:
        st = c.get('saved_traps') or []
        if (c.get('trapping_level') or 0) >= ROYAL_LEVEL and st and all(not t.get('key') or t.get('critters') == 0
                                                                       or t.get('exp_only') for t in st):
            lines.append(dict(kind='switch', tier=2,
                              text=f"{c['name']}: switch EXP-only traps to critter traps",
                              why=f"trapping {c['trapping_level']} is past Royal Traps ({ROYAL_LEVEL}), EXP traps add no critters"))

    # ---- 4. refinery critter sinks (T139) ----
    # Toolbox parsers/world-3/refinery.ts hasMissingMats: a salt stalls when stock < floor(rank^1.5) x quantity per
    # cycle (non-salt mats). Line only when an active salt is short; cover in cycles goes to notes.
    try:
        salts = d.get('account.refinery').get('salts') or []
    except Exception as e:
        salts = []; missing.append(f'refinery: {e}')
    for sl in salts:
        for m in sl.get('cost') or []:
            rn = str(m.get('rawName') or '')
            if not rn.startswith('Critter'): continue
            per = int((sl.get('rank') or 0) ** 1.5) * (m.get('quantity') or 0)
            have = m.get('totalAmount') or 0
            salt = (sl.get('saltName') or '').replace('_', ' ')
            crit = ('shiny ' if rn.endswith('A') else '') + names.get(rn.rstrip('A'), rn)
            if sl.get('active') and per and have < per:
                lines.append(dict(kind='refinery', tier=1,
                                  text=f"Refinery stalled on {crit}: put traps on {crit} (W3 refinery, {salt})",
                                  why=f"each cycle eats {_rnd(per)}, you hold {_rnd(have)}"))
            elif per:
                notes.append(f"Refinery {salt}: {_rnd(per)} {crit}/cycle at rank {sl.get('rank')}, "
                             f"stock {_rnd(have)} = {_rnd(have // per)} cycles")

    # ---- 5. ballot / Meritocracy weeks that move trapping (T139) ----
    # Toolbox parsers/world-2/voteBallot.ts: active = on this week's ballot (index in voteCategories[1:] / voteCat2[1:]).
    try:
        vb = d.get('account.voteBallot') or {}
    except Exception as e:
        vb = {}; missing.append(f'ballot: {e}')
    low_lv = [c['name'] for c in chars if (c.get('trapping_level') or 0) < ROYAL_LEVEL]
    for b in vb.get('meritocracyBonuses') or []:
        desc = (b.get('description') or '').lower()
        if b.get('active') and 'shiny_critters' in desc:
            lines.append(dict(kind='ballot', tier=1,
                              text=f"W7 Meritocracy: vote shiny critters (+{_rnd(b.get('bonus') or 0)}%), then short boxes on shiny targets",
                              why="rare shiny week; every trap already hits the shiny cap, so the multiplier is pure gain per collection"))
    for b in vb.get('bonuses') or []:
        desc = (b.get('0') or '').lower()
        if b.get('active') and 'trapping_exp' in desc and low_lv:
            lines.append(dict(kind='ballot', tier=2,
                              text=f"W2 Bonus Ballot: trapping EXP (+{_rnd(b.get('bonus') or 0)}%) is up, vote it for {', '.join(low_lv)}",
                              why=f"they are under trapping {ROYAL_LEVEL} (Royal Traps)"))

    # ---- 6. critter-cost bubbles (T140) ----
    # Next-level cost from the upgrade engine (results/corgan/upgrades.json bubbles rows, his bubbleUpgradeCosts).
    # Zack T135: past ~100M a level, No Bubble Left Behind / atom discounts cover it (his read) -> note only.
    # Line only when under that bar and the stock is short (a trapping need); affordable = Cat's alchemy, note only.
    def _crit(rn):
        return ('shiny ' if rn.endswith('A') else '') + names.get(rn.rstrip('A'), rn)
    try:
        bub = json.loads((ROOT / 'results/corgan/upgrades.json').read_text())['systems']['bubbles']['rows']
    except Exception as e:
        bub = []; missing.append(f'bubbles: {e}')
    for r in bub:
        for m in r.get('cost') or []:
            rn = str(m.get('item') or '')
            if not rn.startswith('Critter'): continue
            need, have = m.get('amount') or 0, d.item_count(rn)
            nm = r['name'].title()
            if need >= BUBBLE_BAR:
                notes.append(f"Bubble {nm} {r['level']} -> {r['level'] + 1}: {_rnd(need)} {_crit(rn)}, past {_rnd(BUBBLE_BAR)} (No Bubble Left Behind / atoms)")
            elif have < need:
                lines.append(dict(kind='bubble', tier=3,
                                  text=f"Traps on {_crit(rn)} for bubble {nm} {r['level']} -> {r['level'] + 1}",
                                  why=f"needs {_rnd(need)}, you hold {_rnd(have)}"))
            else:
                notes.append(f"Bubble {nm} {r['level']} -> {r['level'] + 1}: {_rnd(need)} {_crit(rn)}, held {_rnd(have)} (affordable, alchemy)")

    # ---- 7. critter crafts not on the Slab yet (T140) ----
    # Recipes from sources/toolbox/crafts-critter.json (Toolbox crafts.json, critter-using only). Needed = item never
    # obtained (Slab, account.looty slabItems obtained False); sub-crafts already obtained count as done (my read).
    try:
        rec = json.loads((ROOT / 'sources/toolbox/crafts-critter.json').read_text())['recipes']
        got = {i.get('rawName') for i in d.get('account.looty').get('slabItems') or [] if i.get('obtained')}
    except Exception as e:
        rec, got = {}, set(); missing.append(f'crafts: {e}')
    def _need(mats, mult, acc):
        for m in mats:
            if 'raw' in m: acc[m['raw']] = acc.get(m['raw'], 0) + m['qty'] * mult
            elif m['sub'] not in got: _need(m['mats'], mult * m['qty'], acc)
        return acc
    for raw, rc in rec.items():
        if raw in got: continue
        acc = _need(rc['critters'], 1, {})
        short = {k: v for k, v in acc.items() if d.item_count(k) < v}
        if short:
            lines.append(dict(kind='craft', tier=3,
                              text=f"Traps on {', '.join(_crit(k) for k in short)} for {rc['name']} (anvil craft, not on your Slab yet)",
                              why='needs ' + ', '.join(f"{_rnd(v)} {_crit(k)} (hold {_rnd(d.item_count(k))})" for k, v in short.items())))
        elif acc:
            notes.append(f"Craft {rc['name']}: critters covered, not on Slab yet")

    # ---- 3. shinies: what drives the rate ----
    notes.append("Shinies: every trap already hits the shiny cap (1 per collection), so shiny/hr = collections/hr; "
                 "short boxes win for shinies, long boxes for critters")
    return dict(lines=lines, missing=missing, notes=notes, usual_box=usual, placed=placed,
                save_utc=traps.get('save_utc'), snapshot=traps.get('snapshot'))


if __name__ == '__main__':
    import sys
    sys.path.insert(0, str(ROOT))
    p = plan()
    print('usual box', p['usual_box'], 'placed', p['placed'])
    for l in p['lines']: print(f"[t{l['tier']} {l['kind']}] {l['text']} | {l['why']}")
    for n in p['notes']: print('note:', n)
    print('missing', p['missing'])
