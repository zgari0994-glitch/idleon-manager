---
name: advice_fish
description: Advice Fish: state, how it works, links, plan, today
---
# Advice Fish

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/advice-fish (guide L169)
- AutoReview: Advice Fish
- Planner: NONE (nothing checks this yet)
- Creator rows: 68
- Findings: none
- Open gaps: 18: Pink Jellyfish unlock: what it takes
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # feeds Spelunking (main goal)
goal: "Spelunking lines first while Spelunking is the goal: Being Tired (stamina) then Sleeping (AFK gains)"
coverage: partial   # Griffy: Life and Death helps clearing; Spelunk-first order is my read
ladder:
  - {tier: 1, target: "Advice on Being Tired 4 -> up (Spelunking max stamina, +0.08%/level per fan source)", source: "my read", date: "2026-11-28"}   # fan (DigitalTQ 2026-09-09): coins, diminishing returns
  - {tier: 2, target: "Advice on Sleeping 0 -> 1 (+Spelunking AFK gains), 1.03e31", source: "my read", date: "2026-11-28"}
  - {tier: 3, target: "Life and Death 69 (W7 respawn) as funds allow", source: "Griffy", date: "2026-08-29"}   # IbKDBxBJRzQ 00:20:09: not production, helps clearing mobs + militia; fan (DigitalTQ): +0.1% W7 respawn/level
objective: {rung: 1, now: "Being Tired 4, next 1.80e29", target: null, eta_days: null}
check: {cadence: weekly, who: "Autisticles", look_at: "currency vs next cost"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy Advice on Being Tired when affordable", stat: "spelunk stamina", gain_pct: null, unblocks: [spelunk], source: "Griffy 2026-08-29 IbKDBxBJRzQ 00:20:09 (my read on order)", active_min: 2, wait_hr: null, cost: "1.80e29", urgent: false}
# Zack 2026-11-28: no creator order, go with the Spelunk-first read. 73 total levels (data lives under Spelunking saveTotals)
# GAP: no creator order (T1/T2 my read). Currency = coins, level req = total character levels (fan: DigitalTQ, verify); balance not exposed by the parser.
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
# gap: WAITING CREATOR: no Griffy/Pulse order (Batch 3 search); Spelunk-first stays my read.

<!-- STAGES:START -->
```yaml
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above (r1 + r2 order = my read, Zack-approved 2026-11-28); no newer guidance claims give targets
# Save 20261220T1548: Life and Death 107, Being Tired 43, Sleeping 6, Murder One 11; Being Smart, Materialism, Settlement at 0 (no creator row for them)
# FLAGS for spec review (ladder not changed): r2 passed (Sleeping 6 vs 0 -> 1); r1 now-number stale (Being Tired 43, ladder says 4); r3 "69" doesn't match the save (Life and Death 107), reads like the 11-28 level, so no target set
stages:
  - {stage: "Mid W7", label: "Advice on Being Tired up (stamina)", note: "Ladder r1: Spelunking max stamina while Spelunking is the goal; no target given", source: "my read (approved ladder)", date: "2026-11-28",
     drivers: [{name: "Being Tired level", data: "account.adviceFish.upgrades.1.level"}]}
  - {stage: "Mid W7", label: "Advice on Sleeping 1 (AFK gains)", note: "Ladder r2: Spelunking AFK gains", source: "my read (approved ladder)", date: "2026-11-28",
     drivers: [{name: "Sleeping level", data: "account.adviceFish.upgrades.2.level", target: 1}]}
  - {stage: "Late W7", label: "Advice on Life and Death as funds allow", note: "Ladder r3: helps clearing and militia, not production; upgrades are very expensive", source: "Griffy 2026-08-29 IbKDBxBJRzQ 00:20:09", date: "2026-08-29",
     drivers: [{name: "Life and Death level", data: "account.adviceFish.upgrades.0.level"}]}
```
<!-- STAGES:END -->
