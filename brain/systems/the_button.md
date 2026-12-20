---
name: the_button
description: The Button: state, how it works, links, plan, today
---
# The Button

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/the-button (guide L175)
- AutoReview: The Button
- Planner: model/w7minis.py
- Creator rows: 7
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 8 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # once unlocked: Spelunking POW, Class EXP, Cooking Speed, crop evo, masterclass drop rate multis
goal: "Unlock The Button, then press every task as it comes and use both weekly insta skips on walls"
coverage: partial   # bonuses + skips sourced; unlock path from cards, press order my read; audit 2026-11-28: unlock rungs = game progression (Toolbox/cards4), no creator needed
ladder:
  - {tier: 1, target: "Unlock The Button (W7 map push + Totle Research level, per cards4)", source: "Toolbox/cards4", date: "2026-11-28"}
  - {tier: 2, target: "Use both weekly insta skips on the walls; insta skip is S tier, only way through some walls", source: "Pulse", date: "2026-09-02"}   # oRTdKQdYJv0 00:22:26
  - {tier: 3, target: "Manta Ray (1.5x all Button bonuses) when it fits", source: "Griffy", date: "2026-07-19"}   # 8C9vFwK6bUg 00:34:18
objective: {rung: 1, now: "locked (totalPresses 0, 0 insta skips/week)", target: "unlocked", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "button.totalPresses + currentTask; until unlocked, the gate on Totle's card"}
buffs: []
triggers:
  - {when: "totalPresses > 0", do: "switch check to the current task requirement + weekly 2 insta skips"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: unlock, do: "Totle: W7 map push + Research level to unlock Jelly Operator / The Button", stat: "unlock", gain_pct: null, unblocks: [the_button, jelly_operator], source: "cards4 2026-11-28", active_min: null, wait_hr: null, cost: null, urgent: false}
  - {kind: routine, do: "After unlock: spend both weekly insta skips on the hardest wall (Pulse S tier)", stat: "presses", gain_pct: null, unblocks: [], source: "Pulse 2026-09-02 oRTdKQdYJv0 00:22:26", active_min: 2, wait_hr: null, cost: null, urgent: false}
# Presses are heavily time-gated (Pulse 2026-11-16); AutoReview lists 25 press requirements (Slab 500 items, Spelunk LV 27, 133x Class EXP ...). Exact unlock condition not in parser.
# audit: after unlock, Pulse 2026-09-12 3VlaPX_gLkA 00:20:29 Legal Cheating Button to 3-4 (older: 2026-10-16 wL0qRyP7GGU calls the doubler bait); Pulse 2026-11-16 presses are time-gated.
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
# T257 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview lists Button press tasks inside W7, not a stage here); rows from the approved GOAL ladder above
# Save 20261220T1548: unlocked, 74 total presses; current task "total Palette Multi 47x in Gaming", 36.3 of 46.5; 0 insta skips per week, 0 left; bonus multi 1.5x (reads as the Manta Ray 1.5x, my read)
# FLAGS for spec review (ladder not changed): r1 passed (74 presses, not 0); objective stale (unlocked); r3 looks passed (bonus multi 1.5); r2 can't be used yet: 0 insta skips per week in the save (the skip comes from a Research grid square per Pulse 09-02)
stages:
  - {stage: "Early W7", label: "Unlock The Button (W7 map push + Totle Research level)", note: "Ladder r1", source: "Toolbox/cards4", date: "2026-11-28",
     drivers: [{name: "Total presses", data: "account.button.totalPresses"}]}
  - {stage: "Mid W7", label: "Use both weekly insta skips on the walls (S tier, only way through some walls)", note: "Ladder r2; presses are time-gated (Pulse 11-16)", source: "Pulse", date: "2026-09-02",
     drivers: [{name: "Insta skips per week", data: "account.button.instaSkipsPerWeek", target: 2}, {name: "Insta skips left", data: "account.button.instaSkipsLeft"}, {name: "Current task progress", data: "account.button.currentTask.progress"}, {name: "Current task requirement", data: "account.button.currentTask.requirement"}]}
  - {stage: "Late W7", label: "Manta Ray (1.5x all Button bonuses) when it fits", note: "Ladder r3", source: "Griffy", date: "2026-07-19",
     drivers: [{name: "Button bonus multi", data: "account.button.bonusMulti", target: 1.5}]}
```
<!-- STAGES:END -->
