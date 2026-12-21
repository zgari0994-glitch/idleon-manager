---
name: merits
description: Merits: state, how it works, links, plan, today
---
# Merits

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistronaut
- Toolbox: task-board/merits (guide L217)
- AutoReview: none (AutoReview does not rate it)
- Planner: NONE (nothing checks this yet)
- Creator rows: 401
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Max the last 3 merits (61/64 maxed)"
coverage: partial   # rungs = Toolbox counts; Tab 4/5 value + Emperor order graded by Griffy 2025-04-29 (pre-W7, older); no W7-era merit tier list
ladder:
  - {tier: 1, target: "W5 Tab 4 Talent Points 19 -> 20", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "W6 Tab 5 Talent Points 8 -> 20", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "W6 Emperor Recipes 4 -> 9", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: "19/20", target: "20/20", eta_days: null}
check: {cadence: weekly, who: "Autistronaut", look_at: "merit points available"}
buffs:
  - {source: "task board merit points", world: 5, owned: null, now: null, next: null, owner: "Autistronaut"}
triggers:
  - {when: "all 64 maxed", then: "drop to a one-line check"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Spend merit points: W5 Tab 4 last level, then W6 Tab 5", stat: "talent pts", gain_pct: null, unblocks: [], source: "my_read", active_min: 1, wait_hr: null, cost: null, urgent: false}
# order is my read (talent pts before Emperor recipes); Emperor recipes likely tie to Zemo
# Griffy 2025-04-29 2uttzGUkj6o (older, pre-W7): Tab 4 +3 TP/level = low C / top F, leveling is easy with Vault + alchemy (00:25:02).
# Griffy 2025-04-29 00:31:10-00:32:42: Tab 5 TP buffed to 100 for 20 points = bottom A, S once all masterclasses are out; masterclasses don't get alchemy talent points. So Tab 5 is the bigger one; Tab 4 first only because it is 1 point from max (my read).
# Griffy 2025-04-29 00:37:16: boss armor recipe merits, buy order troll -> croc -> godshard -> emperor (Emperor armor was predicted better than Godshard).
# gap: WAITING CREATOR: last 3 merits only graded pre-W7 (Griffy 2025-04-29).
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
# T262 queue 96 stages block. Stage tag per row = my read (no creator names merit stages); rows from the approved GOAL ladder above
# Save 20261220T2226: W5 Tab 4 TP 20/20, W6 Tab 5 TP 18/20, Emperor recipe 4/4; still open elsewhere: W3 miniboss star talents 0/5, Nautilus Shoes recipe 0/4
# FLAGS for spec review (ladder not changed): r1 passed (20/20); r2 start stale (8, now 18); r3 "Emperor 4 -> 9" doesn't match the save (Emperor max is 4, already maxed; 9 is Kattle's max); goal "61/64" stale
stages:
  - {stage: "Late W6", label: "W5 Tab 4 Talent Points 20/20", note: "Ladder r1", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Tab 4 TP merit", data: "account.meritsDescriptions.4.0.level", target: 20}]}
  - {stage: "Early W7", label: "W6 Tab 5 Talent Points to 20", note: "Ladder r2", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Tab 5 TP merit", data: "account.meritsDescriptions.5.0.level", target: 20}]}
  - {stage: "Early W7", label: "W6 Emperor Recipes", note: "Ladder r3", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Emperor recipe merit", data: "account.meritsDescriptions.5.5.level"}]}
```
<!-- STAGES:END -->
