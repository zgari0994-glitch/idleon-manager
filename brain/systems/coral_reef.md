---
name: coral_reef
description: Coral Reef: state, how it works, links, plan, today
---
# Coral Reef

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistachio
- Toolbox: world-7/coral-reef (guide L166)
- AutoReview: Coral Reef
- Planner: model/reef.py
- Creator rows: 38
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # daily coral -> reef upgrades (Divinity, Lumi, DMG, Sneaking symbols)
goal: "Grow daily coral, rescue every Lil' Fishy, stack Divinity PTS before Divinity ballot weeks"
coverage: partial
ladder:
  - {tier: 1, target: "Coral Restoration (Red 10) Legend Talent point, mid priority", source: "Pulse 2026-09-25 C tier (older: Griffy 2025-11-10 GIs09k2bhkY 00:12:52 'must'); Legend Talent + 30%/lv = gameslikefinder (fan)", date: "2026-09-25"}
  - {tier: 2, target: "Rescue the new Lil' Fishy (new reef upgrade; save shows 3 corals unlocked)", source: "Pulse 2026-10-14 NlppEKJNCZM 00:04:29 + 2026-10-16 NEQ-qRLEfC4 00:01:32", date: "2026-10-16"}
  - {tier: 3, target: "Stack Divinity PTS ahead of Divinity ballot weeks (W2 ballot)", source: "Pulse 2026-10-16 R2Tm1pY_1Ls 00:16:51", date: "2026-10-16"}
objective: {rung: 1, now: "336 coral owned, 3 corals unlocked", target: "Coral Restoration Legend Talent owned", eta_days: null}
check: {cadence: daily, who: "Autistachio", look_at: "coralReef owned + corals unlocked"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Check Coral Restoration (Red 10) Legend Talent; put a point in when Legend points allow (mid priority)", stat: "daily coral", gain_pct: 60, unblocks: [], source: "Pulse 2026-09-25 C tier; older: Griffy 2025-11-10 GIs09k2bhkY 00:12:52", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: routine, do: "Find and rescue the new Lil' Fishy in World 7 (check in game which fish are missing)", stat: "reef upgrades", gain_pct: null, unblocks: [], source: "Pulse 2026-10-16 NEQ-qRLEfC4 00:01:32", active_min: 10, wait_hr: null, cost: null, urgent: false}
# creator rule of thumb (Griffy 2025-11-10 00:13:00-00:13:31): coral only comes daily, so the reef is time-gated; each upgrade is small (7/5/3%). Green coral section gives Sneaking symbols (00:20:07).
# fan (DigitalTQ / gameslikefinder): other daily coral = Clamworks +20% at 10B pearls, Jade Emporium +20%, Arcade +5% (C tier).
# Coral Kid cheap levels moved to divinity_coral_kid 2026-11-28 (Zack) to avoid two cards for the same buys.
# gap: no creator reef upgrade buy order; which Lil' Fishies are rescued not read from parser; Coral Restoration Pulse C vs Griffy must (newest wins).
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
