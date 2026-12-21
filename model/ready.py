"""Queue 93 (A: Zack 2026-12-19 "add their checks to ours"): ready-to-claim checks, our own code on model/data.py.
Idea source: sharkebu/idleon-advisor (GPL-3.0), ideas only, no code copied. Missing field = DataMissing -> listed missing.
Built so far: (b) boosted dungeon runs (Global, W2 Dungeons) + open Equinox dungeon dreams (Global, W3 Equinox), (d) Boron particle uses (Global, W2 Alchemy), (e) 20+ h unclaimed AFK (character card),
(f) unused Gilded Stamps (Global, W1 Stamps), (c) statue Onyx/Zenith stacks (character card, biggest holder).
TODO in queue 93: (a) crafts, (g) Tome pace."""
import re

import data as Dm

AFK_HOURS = 20   # Zack's bar (queue 93 e)


def build(act, full):
    out, missing = [], []
    try: D = Dm.load()
    except Exception as e: return [], [f"ready: {e}"]
    save_s = D.get('_meta')['parsed_at_save_time']
    from datetime import datetime, timezone
    save_utc = datetime.fromtimestamp(save_s, timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    try:                                               # (e) AFK: afkTime = ms when the AFK timer last reset (claim / swap)
        for c in D.get('characters'):
            t = c.get('afkTime')
            if not t: missing.append(f"ready afk: {c.get('name')} afkTime empty"); continue
            h = (save_s - t / 1000) / 3600
            if h >= AFK_HOURS:
                out.append(act(full.get(c['name'], c['name']), 'AFK',
                               f"Claim AFK gains first: {h:.0f}h unclaimed",
                               f"over the {AFK_HOURS}h bar; on {c.get('afkType', '?').lower()} at {c.get('afkTarget', '?').replace('_', ' ')}",
                               1, 0, 'ready.py', save_utc))
    except Dm.DataMissing as e: missing.append(f"ready afk: {e}")
    try:                                               # (b) boosted dungeon runs sitting unused
        n = D.get('account.dungeons.boostedRuns', allow_empty=True)
        if n:
            out.append(act('Global', 'Dungeons', f"Dungeons: {n} boosted runs unused",
                           'boosted runs are banked; spend them on dungeon runs for credits/flurbos', 2, 0, 'ready.py', save_utc))
    except Dm.DataMissing as e: missing.append(f"ready dungeons: {e}")
    try:                                               # (b) open Equinox dreams that need dungeons (Toolbox equinox.challenges:
        dr = D.get('account.equinox.challenges')        # active = open now, current -1 = done, locked = later)
        for c in dr:
            lab = str(c.get('label', '')).replace('_', ' ')
            if not c.get('active') or not re.search(r'dungeon|flurbo', lab, re.I): continue
            short = re.split(r'\. |, in a party| in a party', lab)[0].strip()
            w = re.search(r'final (W\d) Dungeon boss', lab)
            if w: short += f" (last {w[1]} dungeon boss)"
            runs = D.get('account.dungeons.boostedRuns', allow_empty=True)
            out.append(act('Global', 'Equinox', f"Equinox: open dream needs dungeons: {short}",
                           f"{c.get('current', 0)}/{c.get('goal', '?')} done; clears it for {str(c.get('reward', '?')).replace('_', ' ')}"
                           + (f"; {runs} boosted dungeon runs banked" if runs else ''), 2, 0, 'ready.py', save_utc))
    except Dm.DataMissing as e: missing.append(f"ready equinox dreams: {e}")
    try:                                               # (d) Boron particle bubble upgrades left today
        left = D.get('account.accountOptions')[135]            # Toolbox OPT.alternateParticles (bubbles page "Particle upgrades")
        if left:
            out.append(act('Global', 'Alchemy', f"Alchemy: {left} particle bubble upgrades left today",
                           'unused ones are lost at the daily reset; ' + _particle_targets(D), 2, 0, 'ready.py', save_utc))
    except (Dm.DataMissing, IndexError, TypeError) as e: missing.append(f"ready particles: {e}")
    try:                                               # (f) Gilded Stamps banked: Toolbox OPT.gildedStamps = accountOptions[154]
        g = D.get('account.accountOptions')[154]
        if g:
            out.append(act('Global', 'Stamps', f"Stamps: {g} Gilded Stamp{'s' if g > 1 else ''} unused",
                           _gilded_target(D), 2, 0, 'ready.py', save_utc))
    except (Dm.DataMissing, IndexError, TypeError) as e: missing.append(f"ready gilded: {e}")
    try:                                               # (c) statue tier stacks (Toolbox getStatuesReadyToUpgrade)
        out += _statue_stacks(D, act, full, save_utc)
    except (Dm.DataMissing, IndexError, TypeError) as e: missing.append(f"ready statues: {e}")
    return out, missing


STACK = {1: (20000, 'Onyx'), 2: (1_000_000, 'Zenith')}   # Toolbox statues.ts: drop EXACTLY this stack at the Statue Man (W1 town)
BUILD_SHARE = 0.10                                        # my read: below 10% of the stack a "stop depositing" line is noise


def _statue_stacks(D, act, full, save_utc):
    """(c) Gold statue + exactly 20K -> Onyx (Statue Man tier 2+), Onyx + exactly 1M -> Zenith (tier 3+), stack gathered
    from storage + bags onto one character; index 0 skipped (game check). Statue Man tier = accountOptions[69].
    Ready -> line on the biggest holder. Not ready but 10%+ owned -> "stop depositing" line on the biggest holder."""
    tier = D.get('account.accountOptions')[69] or 0
    grades = D.get('account.statueGrades')
    store = {i['rawName']: i.get('amount') or 0 for i in D.get('account.storage.list', True)}
    out = []
    for st in D.get('account.statues'):
        i = st['statueIndex']; g = grades[i] if i < len(grades) else 0
        if i == 0 or g not in STACK or tier < g + 1: continue
        need, to = STACK[g]; raw = f"EquipmentStatues{i + 1}"; name = st['name'].replace('_', ' ').title()
        held = {c['name']: sum(x.get('amount') or 0 for x in c.get('inventory') or [] if x.get('rawName') == raw) for c in D.get('characters')}
        who, top = max(held.items(), key=lambda kv: kv[1])
        total = top + sum(v for k, v in held.items() if k != who) + store.get(raw, 0)
        if top == 0 or total < need * BUILD_SHARE: continue
        f = lambda n: f"{n:,}"
        if total >= need:
            pull = '' if top >= need else f" (pull {f(need - top)} more from storage/other bags first)"
            out.append(act(full.get(who, who), 'Statues', f"Statues: drop exactly {f(need)} {name} statues at the Statue Man -> {to}",
                           f"{to} tier is ready: {f(top)} on this character, {f(total)} owned in all{pull}; drop the exact stack, not a deposit",
                           1, 0, 'ready.py', save_utc))
        else:
            out.append(act(full.get(who, who), 'Statues', f"Statues: stop depositing {name}, build the {f(need)} stack here",
                           f"{f(total)} / {f(need)} owned ({f(top)} on this character); {to} needs one exact stack, deposits eat it",
                           2, 0, 'ready.py', save_utc))
    return out


def _gilded_target(D):
    """(f) A Gilded Stamp cuts one max-level raise's material cost 95% (Toolbox getMaterialCost x0.05).
    Target (my read of "costliest material"): a stamp at max level whose +1 moves a stat 0.1%+ in the upgrade engine,
    picked by the biggest share of owned material the raise eats (the raise furthest from payable without it)."""
    import json, pathlib, brain
    f = pathlib.Path(__file__).resolve().parent.parent / 'results' / 'corgan' / 'upgrades.json'
    u = json.load(open(f)); s = u['systems']['stamps']
    rows = {r['key']: r for r in s.get('rows') or []}
    best = {}
    for ch in s.get('characters') or []:
        for st in ch.get('stats') or []:
            for x in brain._ranked_lists(st):
                g = x.get('gain_pct') or 0
                if g >= brain.MIN_GAIN and g > best.get(x['key'], (0,))[0]:
                    best[x['key']] = (g, brain.STAT.get(st['stat'], st['stat']), brain.FULL.get(ch.get('name'), ch.get('name')))
    live = {t['rawName']: t for tree in D.get('account.stamps').values() for t in tree}
    cands = []
    for k, (g, lab, who) in best.items():
        m = (rows.get(k) or {}).get('max_raise_first'); t = live.get(k) or {}
        if not m or t.get('level', 0) < t.get('maxLevel', 1): continue     # only stamps still at max on this save
        cost = t.get('materialCost') or m.get('material_cost') or 0; own = m.get('owned') or 0
        if cost > 0: cands.append((cost / max(own, 1), k, g, lab, who, m.get('material'), cost, own))
    if not cands: return 'no max-level stamp raise moves a stat 0.1%+; keep it for the next raise that does'
    _, k, g, lab, who, mat, cost, own = max(cands)
    age = '' if u.get('snapshot') == D.stamp else f" (stamp ranking from save {u.get('snapshot')})"
    return (f"use it on the {rows[k]['name']} max raise: 95% off cuts {brain.short(cost)} {mat} to ~{brain.short(cost * 0.05)} "
            f"(you have {brain.short(own)}); +1 level = {brain.pct(g)} {lab} on {who}{age}")


def _particle_targets(D):
    """(d) targets: bubbles whose FIRST ingredient costs 100M+ per level (not Bits / W6 items), ranked by the
    upgrade engine's best gain; particle cost = Toolbox getBubbleAtomCost floor(cost/1e9 x (i+1) x 1.04^i x 100)."""
    import json, pathlib, brain
    f = pathlib.Path(__file__).resolve().parent.parent / 'results' / 'corgan' / 'upgrades.json'
    u = json.load(open(f)); s = u['systems']['bubbles']
    rows = {r['key']: r for r in s.get('rows') or []}
    best = {}
    for ch in s.get('characters') or []:
        for st in ch.get('stats') or []:
            for x in brain._ranked_lists(st):
                g = x.get('gain_pct') or 0
                if g >= brain.MIN_GAIN and g > best.get(x['key'], (0,))[0]:
                    best[x['key']] = (g, brain.STAT.get(st['stat'], st['stat']), brain.FULL.get(ch.get('name'), ch.get('name')))
    picks = []
    for k, (g, lab, who) in sorted(best.items(), key=lambda kv: -kv[1][0]):
        r = rows.get(k) or {}; c = (r.get('cost') or [{}])[0]; amt = c.get('amount') or 0
        if amt < 1e8 or c.get('item') == 'Bits' or str(c.get('item', '')).startswith('W6item'): continue
        i = int(k.rsplit('_', 1)[1]); pc = int(amt / 1e9 * (i + 1) * 1.04 ** i * 100)
        picks.append(f"{r.get('name', k).title()} ({brain.pct(g)} {lab} on {who}, ~{brain.short(pc)} particles a level)")
        if len(picks) == 3: break
    age = '' if u.get('snapshot') == D.stamp else f" (bubble ranking from save {u.get('snapshot')})"
    return ('put them on ' + '; '.join(picks) + age) if picks else 'no particle-eligible bubble moves a stat 0.1%+, spend on any 100M+ bubble'
