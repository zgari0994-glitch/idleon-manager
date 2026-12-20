---
name: minehead
description: Minehead: state, how it works, links, plan, today
---
# Minehead

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/minehead (guide L170)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/w7minis.py
- Creator rows: 120
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Beat more Minehead opponents (9/32, next Threadhead) for its bonuses, 3 tries daily"
coverage: partial   # audit 2026-11-28: no creator push order; Pulse 2026-11-12 rates it low ("only if you care")
ladder:
  - {tier: 1, target: "3 daily tries used every day", source: "my_read (Toolbox", date: "2026-11-28"}
  - {tier: 2, target: "Final-life damage all in (A tier, Pulse 2026-09-02) to beat Threadhead", source: "Pulse", date: "2026-09-02"}
  - {tier: 3, target: "Extra Lives 1/7, Grid Expansion 4/16, Golden Tiles 1/16", source: "my_read (Toolbox", date: "2026-11-28"}
objective: {rung: 2, now: "9 beaten, best hit 2.85K, 1.18K currency at 103/hr", target: "Threadhead", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "tries left, currency vs cheapest damage upgrade"}
buffs: []
triggers:
  - {when: "an opponent falls", then: "note its bonus; re-check next opponent's HP"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Use 3 tries; spend currency on Base Damage I/Mega Damage I (cheapest damage)", stat: "minehead dmg", gain_pct: null, unblocks: [], source: "Pulse 2026-09-02 oRTdKQdYJv0 26:01", active_min: 5, wait_hr: null, cost: "137-172", urgent: false}
# Owner = W7 minigames owner (Zack 2026-11-27). GAP: no Griffy guidance for Minehead; opponent HP not in parser; Pulse says rest of J6 points not worth it now
# audit: Pulse 2026-11-12 6sAjlzBW2sk 00:14:21 minehead upgrades only if you care; 2026-11-07 pj3l9w3oOp8 00:10:12 its damage buff is small vs boost food. gap: no creator upgrade order.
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
# T254 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: 10 of 32 opponents beaten (Threadhead beaten; next Clownhead, max HP 154K); best hit 34.1K; tries left 3 of 3 at save time; 15.5K currency at 602/hr; Final Round Fury 4, Extra Lives 1/7, Grid Expansion 4/16, Golden Tiles 1/16
# No creator push order (GOAL audit: Pulse 2026-11-12 says upgrades only if you care); r3 levels shown as now/max, no targets set
# FLAGS for spec review (ladder not changed): r2 passed (Threadhead beaten); objective stale (10 beaten, best hit 34.1K; ladder says 9 / 2.85K / 1.18K currency); r1 can't be checked from one save (tries left is a point-in-time read)
stages:
  - {stage: "Early W7", label: "3 daily tries used every day", note: "Ladder r1", source: "my_read (Toolbox)", date: "2026-11-28",
     drivers: [{name: "Daily tries left", data: "account.minehead.dailyTriesLeft"}, {name: "Daily tries max", data: "account.minehead.dailyTriesMax"}]}
  - {stage: "Mid W7", label: "Final-life damage all in (A tier) to beat Threadhead", note: "Ladder r2; spend currency on Base Damage I / Mega Damage I, cheapest damage (Pulse 2026-09-02)", source: "Pulse", date: "2026-09-02",
     drivers: [{name: "Threadhead beaten", data: "account.minehead.opponents.9.beaten", target: true}, {name: "Opponents beaten", data: "account.minehead.opponentsBeat"}, {name: "Best hit", data: "account.minehead.bestHit"}, {name: "Final Round Fury level", data: "account.minehead.upgrades.11.level"}]}
  - {stage: "Late W7", label: "Extra Lives 1/7, Grid Expansion 4/16, Golden Tiles 1/16", note: "Ladder r3", source: "my_read (Toolbox)", date: "2026-11-28",
     drivers: [{name: "Extra Lives level (max 7)", data: "account.minehead.upgrades.6.level"}, {name: "Grid Expansion level (max 16)", data: "account.minehead.upgrades.2.level"}, {name: "Golden Tiles level (max 16)", data: "account.minehead.upgrades.8.level"}, {name: "Minehead currency", data: "account.minehead.mineCurrency"}]}
```
<!-- STAGES:END -->
