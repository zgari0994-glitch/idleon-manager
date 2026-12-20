---
name: tome
description: Tome: state, how it works, links, plan, today
---
# Tome

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: world-4/tome (guide L114)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/tome.py
- Creator rows: 114
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # score aggregate, rises as other systems rise
goal: "Tome is a byproduct: close the biggest point gaps only when the owning system is already being worked (Griffy 2026-04-23: don't chase Tome rank)"
coverage: sourced
ladder:
  - {tier: 1, target: "No Tome-only pushes; rank follows account progress", source: "Griffy", date: "2026-04-23"}
  - {tier: 2, target: "Gaming is the main live score driver while others near caps", source: "Griffy", date: "2026-07-29"}
  - {tier: 3, target: "Biggest gaps: Total Bubble LV 310/1750, Lumi Menagerie Rank 144/1200, Arcade Gold Ball shop 155/1200, Menagerie boosts 139/1088, Resource Grade 0/870", source: "data", date: "2026-11-28"}
now_path: "tome.totalPoints"
objective: {rung: 1, now: "36,230 / 65,900 points", target: null, eta_days: null}
check: {cadence: weekly, who: "Zack (weekly review, no owner, Zack 2026-11-28)", look_at: "total points + top 5 gaps"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: qol, do: "None standalone. When working Bubbles/Menagerie/Arcade, note the Tome gain", stat: "tome points", gain_pct: null, unblocks: [], source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:42:49", active_min: null, wait_hr: null, cost: null, urgent: false}
# Resource Grade 0/870 = Royal Guardian resource grades (W7), rises with Royal Guardian work, not a Tome task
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
# T257 queue 96 stages block. Stage tag per row = my read (no creator names Tome stages; Griffy 04-23 says Tome follows account progress); rows from the approved GOAL ladder above, targets are the in-game max points the ladder names
# Save 20261220T2226: 40,724 total points, rank 1 of tops list; top gaps Total Bubble LV 412/1750, Arcade Gold Ball shop 215/1200, Lumi Menagerie Rank 216/1200, Menagerie boosts 178/1088, Royal Statue LV 56/870, Resource Grade 181/870; Gaming rows Bits 298/480, Plants 129/290
# FLAGS for spec review (ladder not changed): objective stale (36,230 vs 40,724 points); r3 numbers stale (310, 144, 155, 139, 0 on 11-28; now 412, 216, 215, 178, 181); r3 misses Total Royal Statue LV 56/870, now a bigger gap than Resource Grade
stages:
  - {stage: "Any", label: "No Tome-only pushes; rank follows account progress", note: "Ladder r1; total points tracked, no target", source: "Griffy", date: "2026-04-23",
     drivers: [{name: "Tome total points", data: "account.tome.totalPoints"}]}
  - {stage: "Late W7", label: "Gaming is the main live score driver while others near caps", note: "Ladder r2", source: "Griffy", date: "2026-07-29",
     drivers: [{name: "Most Gaming Bits Owned points", data: "account.tome.tome[name=Most_Gaming_Bits_Owned].points", target: 480}, {name: "Gaming Plants Evolved points", data: "account.tome.tome[name=Total_Gaming_Plants_Evolved].points", target: 290}]}
  - {stage: "Late W7", label: "Close the biggest gaps when the owning system is worked: Bubbles, Lumi Menagerie, Arcade Gold Ball shop, Menagerie boosts, Resource Grade", note: "Ladder r3; Pulse 10-19: the two Menagerie rows are worth almost 1,000 points", source: "data", date: "2026-11-28",
     drivers: [{name: "Total Bubble LV points", data: "account.tome.tome[name=Total_Bubble_LV].points", target: 1750}, {name: "Lumi Menagerie Rank points", data: "account.tome.tome[name=Luminous_Menagerie_Rank_].points", target: 1200}, {name: "Arcade Gold Ball shop points", data: "account.tome.tome[name=Total_Arcade_Gold_Ball_Shop_Upgrade_LV].points", target: 1200}, {name: "Menagerie boosts points", data: "account.tome.tome[name=Total_Menagerie_Boosts_Upg_LV_].points", target: 1088}, {name: "Resource Grade points", data: "account.tome.tome[name=Total_Resource_Grade_].points", target: 870}]}
```
<!-- STAGES:END -->
