"""Queue 93 (A: Zack 2026-12-19 "add their checks to ours"): ready-to-claim checks, our own code on model/data.py.
Idea source: sharkebu/idleon-advisor (GPL-3.0), ideas only, no code copied. Missing field = DataMissing -> listed missing.
Built so far: (b) boosted dungeon runs (Global, W2 Dungeons), (e) 20+ h unclaimed AFK (character card).
TODO in queue 93: (a) crafts, (b) Equinox dungeon dreams, (c) statue stacks, (d) cauldron particle upgrades, (f) Gilded Stamp, (g) Tome pace."""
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
    return out, missing
