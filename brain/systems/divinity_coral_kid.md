---
name: divinity_coral_kid
description: Coral Kid: state, how it works, links, plan, today
---
# Divinity: Coral Kid shop

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistabish
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: Coral Kid
- Planner: model/reef.py
- Creator rows: 0
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 8 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # divinity -> Class EXP, Blessing cap, Lumi, DMG, Time Elapse
goal: "Coral Kid shop (Divinity tree, paid in Divinity PTS) bought out in a sourced order; 3.21B banked"   # Zack 2026-11-28: own shop under Divinity
coverage: partial   # Singularity sourced (Pulse 2026-10-19, 2026-11-07); no Coral Kid buy order
ladder:
  - {tier: 1, target: "Keep a Div PTS stack for Coral Kid; put characters on the altar early in the week, pre-stack in divinity ballot weeks", source: "Pulse", date: "2026-11-07"}   # pj3l9w3oOp8 00:04:04; older: 2026-10-14 NlppEKJNCZM 00:16:17, 2026-10-13 PnEVVlBrUdQ 00:15:22; currency = Div PTS (Zack confirmed 2026-11-28)
  - {tier: 2, target: "my read (check which upgrade is the first bonus, it is a true multiplier: Pulse 2026-10-16 NEQ-qRLEfC4 00:07:18): Blessing max +4 (93.8M) and volcano link 2.30x Div EXP (34.5M) first, then God Rank Class EXP (396M), then Minor Link (2.16B)", source: "my_read", date: "2026-11-28"}
  - {tier: 3, target: "Singularity: Line 1 (Div PTS multi) and Line 2 (transmute base) about even, lean Line 2; skip Line 3 (Div XP) and Line 4 (Time Elapse on any AFK) for now; Lumi + God Rank DMG unlock when gated (AutoReview)", source: "Pulse + AutoReview", date: "2026-10-19"}   # DiimMepKdIs 00:05:58-00:07:32
  - {tier: 4, target: "Transmute loop: 10-100h on the altar + lots of active kills, then spend ~90% of the claim", source: "Pulse", date: "2026-11-07"}   # pj3l9w3oOp8 00:32:57; transmute = Div PTS x active kills x line multis, time part does not scale (DiimMepKdIs 00:08:42)
objective: {rung: 2, now: "volcano 13, blessing +2 levels, class EXP 1, rest 0; 3.21B points", target: "blessing + volcano + class EXP bought", eta_days: null}
check: {cadence: daily, who: "Autistabish", look_at: "coralReef.coralKidUpgrades vs divinity points"}
buffs: []
triggers:
  - {when: "Total Divinity LV hits a gated upgrade's requirement", do: "add it to the buy list"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy the cheapest Coral Kid levels (Transmute 1, Transmute base 9, Divinity EXP 121, Time Elapsed any AFK 2.2K)", stat: "Divinity PTS / EXP", gain_pct: null, unblocks: [], source: "parser costs, my read (moved from coral_reef 2026-11-28)", active_min: 2, wait_hr: null, cost: "1 / 9 / 121 / 2.2K", urgent: false}
  - {kind: multiplier, do: "Buy Blessing max +4 (93.8M Div PTS) and volcano link (34.5M), then God Rank Class EXP (396M) (my read order)", stat: "divinity", gain_pct: null, unblocks: [], source: "my_read + Pulse 2026-10-13 PnEVVlBrUdQ", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: routine, do: "Transmute after a big active-kill session (whoever farmed that day, my read), spend ~90% of the claim", stat: "Singularity spirals", gain_pct: null, unblocks: [], source: "Pulse 2026-11-07 pj3l9w3oOp8 00:32:57", active_min: 3, wait_hr: null, cost: null, urgent: false}
# Creator rule of thumb (Griffy 2026-01-29 Rr5KiEflTWE 00:19:15): pick Divinity over Nugget because Coral Kid makes divinity endgame relevant.
# GAP: no Coral Kid buy order (T2 my read); data_map points at divinity, should be coralReef.coralKidUpgrades.
# Data lives at coralReef.coralKidUpgrades, but data_map.yaml points divinity_coral_kid at divinity (lookup shows divinity data). Griffy: Coral Kid makes divinity endgame relevant (2026-01-29), amplifies Arctis (2026-07-19).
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
# gap: WAITING CREATOR: Coral Kid buy order (Batch 3 search).
