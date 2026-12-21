"""Park design (A: Zack, Sweep fixes follow-up thread, 2026-12-21 "Build park design (approved)").

Approved text: "Parks come from the most-behind list (5.9 layer 1), checked against what Griffy, Pulse and Nocturne
call the bottlenecks at your stage. Each character parks where it moves the most-behind system that it can actually
push from an AFK map. If that's W7 kills, it stays. If it's drop rate, a Death Note mob, a skill, or something feeding
Spelunking power, it goes there. Each park shows the system it pushes, how far behind that system is, and the source.
No question goes to you when the data or a creator can answer it."

Runs after layers.py (needs the fresh most-behind list) and before cards96.py. Walks plans/layers.json systems in
order (already most-behind first) and takes the first one with an AFK adapter, i.e. a system that AFK kills on a map
actually move. Rewrites brain.json cards[n]['park']; the old chain park stays as 'park_chain'. Systems above the pick
that don't move from AFK are named in the why, so the skip is visible, never silent.

Adapters (each reads only results files, never guesses):
- death_note: map whose mob reaches its next skull (or eclipse) soonest at this character's AFK kill rate
  (creator ladder "next skull, closest mob first"). Kills a character banks in one claim come off that mob's need
  before the next character picks, so nobody doubles up on a mob that's already covered.
- world_progress / combat: highest world it clears safely, most kills there (the old chain rule).
Not AFK-pushable yet (no adapter): every other system, listed in NOT_AFK with the reason where known.
"""
import json, math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from afk import NICK as _FULL   # nickname -> save name (one source of truth)

ROOT = Path(__file__).resolve().parent.parent
RES, PLANS = ROOT / 'results' / 'corgan', ROOT / 'plans'
NICK = {v: k for k, v in _FULL.items()}
# Why a system is skipped for parks (shown so the skip is visible). Missing key = "no AFK adapter yet".
# Systems pushed by AFK time itself, on any map, for some characters (so the map goes to the next system and the
# park says it banks this too). Grimoire (A: Zack T266): Charred Bones drop from AFK hours on the two Death Bringers,
# Zemo and Topher; all go to Zemo, and each one used = 1h of AFK bones.
AFK_ANY = {'grimoire': ({'Zemo', 'Topher'}, 'AFK hours drop Charred Bones, all go to Zemo')}
NOT_AFK = {'compass': 'dust only drops in active Tempest Form (idleon.wiki)'}


def short(x):
    x = float(x or 0)
    for d, s in ((1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if x >= d: return f"{x / d:.3g}{s}"
    return f"{x:.0f}"


def load(p):
    return json.load(open(p)) if p.exists() else None


def safe_maps(ch):
    return [m for m in ch['maps'] if (m.get('survivability') or 0) >= 100 and not m.get('partial')]


def behind_text(s):
    b = s['behind']
    t = f"{s['key'].replace('_', ' ').capitalize()} (#{s['_rank']} most behind: {b['stage']} vs account {b['account_stage']})"
    src = next((c for c in s.get('creators') or [] if c.get('stage') == b.get('next_stage')), None) or \
          next(iter(s.get('creators') or []), None)
    if src: t += f", creator step \"{src['label']}\" ({src['source']}, {src['date']})"
    return t


def dn_targets(dn):
    """map_idx -> (mob name, kills still needed for next skull or eclipse). Done mobs left out."""
    out = {}
    for w in dn.get('worlds') or []:
        for r in w.get('rows') or []:
            need = r.get('kills_to_next')
            if need is None and not r.get('eclipsed') and not (r.get('eclipse_needs_rift20') and (dn.get('rift_level') or 0) < 20):
                need = r.get('kills_to_eclipse')
            if need and r.get('map_idx') is not None:
                out[r['map_idx']] = (r['name'], need, 'eclipse' if r.get('kills_to_next') is None else f"skull {r.get('next_rank')}")
    return out


def pick_death_note(ch, dn, left):
    """left = mob -> kills still needed after characters already parked this run (shared across characters),
    so a mob one character finishes in a claim doesn't pull a second one there."""
    if not left: left.update({t[0]: t[1] for t in dn_targets(dn).values()})
    tg = dn_targets(dn)
    best = None
    for m in safe_maps(ch):
        t = tg.get(m.get('mapIdx'))
        if not t or not m.get('kill_credit') or left.get(t[0], 0) <= 0: continue
        hours = left[t[0]] / (m['kill_credit'] / m['claim_hours'])
        if best is None or hours < best[0]: best = (hours, m, t)
    if not best: return None
    hours, m, t = best
    need = left[t[0]]
    left[t[0]] = need - m['kill_credit']
    when = 'within this claim' if hours <= m['claim_hours'] else (f"~{hours:.0f}h" if hours < 72 else f"~{hours / 24:.0f} days")
    m = dict(m, switch=min(m['claim_hours'], max(1, math.ceil(hours))))
    return m, f"{t[0]} needs {short(need)} more kills for {t[2]}, {when} at {short(m['kill_credit'])} per {m['claim_hours']}h claim"


def pick_world(ch, *_):
    ok = safe_maps(ch)
    if not ok: return None
    m = max(ok, key=lambda m: (m.get('world') or 0, m.get('kill_credit') or 0))
    return m, f"highest world it clears safely, {short(m['kill_credit'])} credited kills per {m['claim_hours']}h"


ADAPTERS = {'death_note': pick_death_note, 'world_progress': pick_world, 'combat': pick_world}


def build():
    L, B = load(PLANS / 'layers.json'), load(PLANS / 'brain.json')
    afk, dn = load(RES / 'afk.json'), load(RES / 'deathnote.json') or {}
    if not (L and B and afk): print('parks: missing layers/brain/afk, chain parks kept'); return
    ranked = [s for s in L['systems'] if s['behind'].get('rated') and (s['behind'].get('score') or 0) > 0]
    for i, s in enumerate(ranked, 1): s['_rank'] = i
    taken = {}   # Death Note kills left per mob, shared across characters
    for ch in afk['characters']:
        nick = NICK.get(ch['name'], ch['name'])
        card = B['cards'].get(nick)
        if card is None: continue
        skipped, park, also = [], None, []
        for s in ranked:
            if s['key'] in AFK_ANY and nick in AFK_ANY[s['key']][0]:
                also.append(f"AFK time on any map also pushes {s['key']} (#{s['_rank']} most behind): {AFK_ANY[s['key']][1]}"); continue
            fn = ADAPTERS.get(s['key'])
            if not fn: skipped.append(s['key']); continue
            r = fn(ch, dn, taken)
            if not r: skipped.append(s['key']); continue
            m, how = r
            why = f"Pushes {behind_text(s)}. {how}."
            park = {'text': f"Park AFK: W{m['world']} {m['map']}", 'why': why, 'system': s['key'],
                    'switch_hours': m.get('switch') or m.get('claim_hours'), 'src': f"layers.json + afk.json ({s['key']})",
                    'save_utc': afk['save_utc']}
            break
        if park is None:
            old = card.get('park') or {}
            park = dict(old, why=(old.get('why', '') + '; nothing on the most-behind list moves from AFK, chain park kept').lstrip('; '))
        if also: park['why'] += ' ' + '; '.join(also) + '.'
        if skipped:
            sk = ', '.join(f"{k.replace('_', ' ')} ({NOT_AFK[k]})" if k in NOT_AFK else k.replace('_', ' ') for k in skipped[:4])
            park['why'] += f" Further behind but not pushed from AFK: {sk}" + (f" +{len(skipped) - 4} more" if len(skipped) > 4 else '') + '.'
        if card.get('park') and 'park_chain' not in card: card['park_chain'] = card['park']
        card['park'] = park
    json.dump(B, open(PLANS / 'brain.json', 'w'), indent=1)
    for n, c in B['cards'].items():
        if c.get('park'): print(n, '|', c['park']['text'], '|', c['park']['why'])


if __name__ == '__main__':
    build()
