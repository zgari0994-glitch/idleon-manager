---
name: gallery
description: Gallery: state, how it works, links, plan, today
---
# Gallery

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistachio
- Toolbox: world-7/gallery (guide L164)
- AutoReview: Gallery
- Planner: model/gallery.py
- Creator rows: 48
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: multiplier   # gallery multiplies trophy + nametag bonuses
goal: "Fill gallery podiums with the strongest trophies and nametags; get Nine Dart Finish and relic nametags"
coverage: partial
ladder:
  - {tier: 1, target: "Ballin nametag (40% drop) in the gallery, then any second tag (true multi, multiplied by gallery)", source: "Griffy", date: "2024-04-27"}   # Griffy 2024-04-27 25bteJumfjg 00:13:55; Nocturne 2025-04-27 mpiBSlozwp0 00:04:21 best drop tag; older: Pulse 2026-10-31 any nametag in
  - {tier: 2, target: "Nine Dart Finish trophy (9% drop rate multi, x four-liner)", source: "Pulse", date: "2026-09-15"}
  - {tier: 3, target: "Relic aquarium nametags via Coral Cave Crab on an Arcane Cultist", source: "Pulse", date: "2026-09-04"}
  - {tier: 4, target: "Podium upgrades: all Lv3, then Lv4 (my read)", source: "my read", date: "2026-11-28"}   # gap: podium upgrade costs/order, no Griffy/Pulse/Nocturne source
objective: {rung: 2, now: "15 podiums (11 Lv2, 2 Lv3, 0 Lv4), bonus multi 1.16", target: "Nine Dart Finish", eta_days: null}
check: {cadence: weekly, who: "Autistachio", look_at: "gallery podiums + AutoReview Gallery missing trophies"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Grind Nine Dart Finish (gets easier after a day or two; easier than Baller)", stat: "drop rate multi", gain_pct: 9, unblocks: [], source: "Pulse 2026-09-15 r43UqKC2axI 00:18:08; play darts on web, less laggy (Pulse 2026-09-12 3VlaPX_gLkA 00:18:10)", active_min: null, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Relic nametags: buy relic aquarium tags in W7 store, Cat hands them to Coral Cave Crab", stat: "nametag", gain_pct: null, unblocks: [], source: "Pulse 2026-09-04 ofuB4YV8gkM 00:08:48", active_min: null, wait_hr: null, cost: null, urgent: false}
  - {kind: routine, do: "King of Food trophy (Picnic Stowaway daily quest, already working)", stat: "20% food effect", gain_pct: 20, unblocks: [], source: "AutoReview + Zack", active_min: null, wait_hr: null, cost: null, urgent: false}
# Rule of thumb (Pulse 2026-08-29 Pxeb4iWgXr4 00:11:59): gallery is "the strongest mechanic in the game"; any gallery bonus multi is top priority.
# Bubba pet = +20% gallery bonus multi (Pulse 2026-08-29 00:11:49), see [[bubba]].
# Fan (DigitalTQ 2026-09-22): duplicate nametags stack 1x/1.6x/2x/2.3x/2.5x for 1-5 copies. Unverified by creators.
# Pulse 2026-08-26 COdTo4Ulrsc 00:09:47 + 2026-08-27 SJ81rSi7UTk 00:02:10: gallery bonus bug, swap any gear/trophy after opening the game for full bonuses (status after 08-27 unchecked).
# gap: WAITING CREATOR: podium upgrade order rung 4 (Batch 3 search).
# Beach Bro trophy = 50% money (Nocturne 2024-02-16 mV9FYO8jR10 00:10:33), see [[money]].
# Podium upgrade costs/order not in claims or parser = my read. Pulse: Yolk Master pet ($35) A tier, paid.
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)
