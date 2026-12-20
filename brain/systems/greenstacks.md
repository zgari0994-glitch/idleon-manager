---
name: greenstacks
description: Greenstacks: state, how it works, links, plan, today
---
# Greenstacks

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistotle
- Toolbox: misc/storage (guide L184)
- AutoReview: Greenstacks, Endangered Greenstacks
- Planner: model/greenstacks.py
- Creator rows: 50
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # greenstack count -> AutoReview milestones, Equinox Dream, bingo
goal: "Push greenstack count on the closest items: 200, then 250, then Pulse's 400"
coverage: sourced
ladder:
  - {tier: 1, target: "200 greenstacks", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "250 greenstacks (Griffy bingo square 230+)", source: "AutoReview + Griffy", date: "2024-10-17"}
  - {tier: 3, target: "400 greenstacks", source: "Pulse", date: "2026-11-16"}
now_path: "storage.greenStacks|len"
objective: {rung: 1, now: 182, target: 200, eta_days: null}
check: {cadence: daily, who: "Autistotle", look_at: "storage.greenStacks count + closest items (model/greenstacks.py)"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Greenstack runs on the closest items (candy + skips)", stat: "greenstacks", gain_pct: null, unblocks: [], source: "Zack plan + Griffy Lt1hV8p84Oc 18:36", active_min: 30, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Sample annoying craft resources (Clam Work resource, frisbees) for easy stacks", stat: "greenstacks", gain_pct: null, unblocks: [], source: "Pulse 2026-10-31 6JgdYbiEKus 00:05:37", active_min: null, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Turn in Equinox Dream 29 (greenstack dream)", stat: "equinox", gain_pct: null, unblocks: [], source: "AutoReview", active_min: 2, wait_hr: null, cost: null, urgent: false}
# Griffy 2026-11-07: spending below 10M doesn't break a stack. Endangered greenstacks (item in a quest turn-in) are listed by AutoReview; protect list is model/protect.json.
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
# T261 queue 96 stages block. Stage tag per row = my read (no creator names greenstack stages); rows from the approved GOAL ladder above
# Save 20261220T2226: 229 greenstacks (looty.greenStackedCount) of 472 stackable items
# FLAGS for spec review (ladder not changed): r1 passed (229 of 200); objective stale (182); now_path storage.greenStacks|len differs from the parser's looty.greenStackedCount (both 229 here)
stages:
  - {stage: "Late W6", label: "200 greenstacks", note: "Ladder r1", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Greenstacks", data: "account.looty.greenStackedCount", target: 200}]}
  - {stage: "Early W7", label: "250 greenstacks (Griffy bingo square 230+)", note: "Ladder r2", source: "Griffy", date: "2024-10-17",
     drivers: [{name: "Greenstacks", data: "account.looty.greenStackedCount", target: 250}]}
  - {stage: "Late W7", label: "400 greenstacks", note: "Ladder r3", source: "Pulse", date: "2026-11-16",
     drivers: [{name: "Greenstacks", data: "account.looty.greenStackedCount", target: 400}, {name: "Greenstackable items", data: "account.looty.greenstackableCount"}]}
```
<!-- STAGES:END -->
