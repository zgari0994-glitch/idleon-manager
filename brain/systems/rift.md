---
name: rift
description: Rift: state, how it works, links, plan, today
---
# Rift

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: world-4/rift (guide L113)
- AutoReview: Rift
- Planner: model/maint.py
- Creator rows: 138
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Rift is complete (65, 'cannot progress further'); only Topher's Super CHOW on the Rift is left"
coverage: sourced
ladder:
  - {tier: 1, target: "Rift 65 cleared", source: "Toolbox", date: "2026-11-28", done: true}   # DONE
  - {tier: 2, target: "Super CHOW on the Rift monster (Autistopher)", source: "AutoReview", date: "2026-11-28"}
objective: {rung: 2, now: "no Super CHOW", target: "Super CHOW done", eta_days: null}
check: {cadence: weekly, who: "Autistopher", look_at: "Rift Super CHOW kill count"}
buffs: []
triggers:
  - {when: "a game update adds rifts", then: "re-open the ladder"}
  - {when: "Super CHOW done", then: "drop to a one-line check"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Fit the Rift Super CHOW into Topher's Super CHOW rotation", stat: "CHOW", gain_pct: null, unblocks: [], source: "AutoReview", active_min: null, wait_hr: null, cost: null, urgent: false}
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
# T252 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above, then guidance claims
# Save 20261220T1548: currentRift 66, rift task list has 70 entries; entry 66 = Ceramic Spirit, "defeat all mobs before they respawn on 3 characters", progress 0. Topher The Rift CHOW done, Super CHOW not (40.9M kills)
# FLAGS for spec review (ladder not changed): r1 says "Rift 65 complete, cannot progress further"; save shows rift 66 open with tasks up to 70, so the GOAL trigger "a game update adds rifts, re-open the ladder" has fired; goal line stale
stages:
  - {stage: "Late W7", label: "Rift 65 cleared", note: "Ladder r1 (marked done)", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Current rift", data: "account.rift.currentRift", target: 65}]}
  - {stage: "True Max", label: "Push the current rift", note: "New rift content teased; push the current rift as far as possible. Not on the ladder (new rows since it was written)", source: "Pulse 2026-11-11 IuEcS10Ay0k 00:06:09", date: "2026-11-11",
     drivers: [{name: "Current rift", data: "account.rift.currentRift"}, {name: "Current rift progress", data: "account.rift.currentProgress"}]}
  - {stage: "True Max", label: "Super CHOW on The Rift", note: "Ladder r2: Topher fits The Rift into his Super CHOW rotation", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Topher The Rift Super CHOW done", data: "characters.9.chow.list.72.done.1", target: true}, {name: "Topher The Rift kills", data: "characters.9.chow.list.72.kills"}]}
```
<!-- STAGES:END -->
