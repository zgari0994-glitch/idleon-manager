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
# gap: WAITING CREATOR: reef buy order; Pulse C (2026-09-25) is newest, shown over Griffy must (2025-11-10) as older.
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

<!-- STAGES:START -->
```yaml
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: Coral Restoration 2/2 (+60% daily coral), 4 corals unlocked, 978 coral owned, reef day gains 205.6, Divinity PTS 449.4B
# FLAGS for spec review (ladder not changed): r1 passed (Coral Restoration maxed 2/2); r2 looks passed (ladder saw 3 corals unlocked, save shows 4, my read); objective now-numbers stale (978 coral, not 336)
stages:
  - {stage: "Late W6", label: "Coral Restoration Legend Talent point (mid priority)", note: "Ladder r1; Pulse C tier, older Griffy said must", source: "Pulse 2026-09-25 (older Griffy 2025-11-10 GIs09k2bhkY 00:12:52)", date: "2026-09-25",
     drivers: [{name: "Coral Restoration level", data: "account.legendTalents.talents.19.level", target: 2}]}
  - {stage: "Mid W7", label: "Rescue the new Lil' Fishy", note: "Ladder r2: new reef fish are on the new map 15 away from World 7 town; no target set (ladder gives no count)", source: "Pulse 2026-10-16 NEQ-qRLEfC4 00:01:32", date: "2026-10-16",
     drivers: [{name: "Corals unlocked", data: "account.coralReef.unlockedCorals"}]}
  - {stage: "Late W7", label: "Stack Divinity PTS ahead of Divinity ballot weeks", note: "Ladder r3 (W2 ballot); no target in the ladder", source: "Pulse 2026-10-16 R2Tm1pY_1Ls 00:16:51", date: "2026-10-16",
     drivers: [{name: "Divinity PTS", data: "account.divinity.divinityPoints"}, {name: "Coral owned", data: "account.coralReef.ownedCorals"}]}
```
<!-- STAGES:END -->
