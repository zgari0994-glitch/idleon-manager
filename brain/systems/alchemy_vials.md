---
name: alchemy_vials
description: Alchemy Vials: state, how it works, links, plan, today
---
# Alchemy Vials

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: world-2/vials (guide L80)
- AutoReview: Vials
- Planner: model/alchemy.py
- Creator rows: 241
- Findings: none
- Checklist: [[alchemy_vials]]: is there a plan, or paused for bigger needs, and why
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder            # vials are flat multipliers; critters from trapping
goal: "Unlock and level every vial, all to level 4+ first"
coverage: partial   # audit 2026-11-28: r1 Griffy; r2 Griffy unlock; r3 Nocturne vial mastery
ladder:
  - {tier: 1, target: "Total level 4+ vials 77 -> 83 (Krabbo and library vial first)", source: "Griffy", date: "2026-03-27"}
  - {tier: 2, target: "Unlock vials 80 -> 82 -> 86", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Maxed vials 52 -> 56 -> 60 -> 65", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: 77, target: 83, eta_days: null}
check: {cadence: daily, who: "Autistocat", look_at: "vial attempts used (Griffy forgets them, 2026-10-28)"}
buffs:
  - {source: "turtle vial is multiplicative, prioritize (Griffy 2026-09-21)", world: 2, owned: null, now: null, next: null, owner: "Autistocat"}
triggers:
  - {when: "vial hits level 4", then: "next lowest vial"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Use all vial attempts", stat: "vial levels", gain_pct: null, unblocks: [], source: "Griffy", active_min: 1, wait_hr: null, cost: null, urgent: true}
# audit 2026-11-28: r2 Unlock vials: Griffy 2025-11-02 Sn28VbELcLw 01:04:42 (unlock by dropping items at the cauldron, once). Count targets 80/82/86 = game data.
# audit 2026-11-28: r3 Maxed vials: Nocturne 2023-08-20 0WwgOEjn99s 00:24:06 (vial mastery +2% to all vials per maxed vial); Nocturne 2023-08-28 Z8LlqZNpMPE 00:18:28 every vial worth it with rift bonuses. Steps 52/56/60/65 = my read.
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
# T250 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview has Vials at Mid W7 tier 25, next tier Late W7); rows from the approved GOAL ladder above
# Save 20261220T1548: 87 vials, max level 13; 61 maxed, 84 unlocked, 82 at level 4+. Below 4: Pickle Jar 1, Canteen Read 2. Locked: Ball Pickle Jar, Shipinabottle, Spiked Drink
# Ladder r2 middle step (82 unlocked) and r3 steps 56 + 60 maxed already passed (84 unlocked, 61 maxed); ladder "now" numbers (77/80/52) are from 11-27. Flagged for spec review, ladder not changed
# r3 (maxed count) has no driver: a count over 87 vials, not one data path. Which vial is Griffy's "Krabbo" / library vial is not named in the save: not guessed
stages:
  - {stage: "Mid W7", label: "Every vial to level 4", note: "Raise every unlocked vial to level 4 (ladder r1: 83 at 4+). 2 left below 4", source: "Griffy 2026-03-27 0qlwJ8Qm-4w 00:34:25", date: "2026-03-27",
     drivers: [{name: "Pickle Jar level", data: "account.alchemy.vials.20.level", target: 4}, {name: "Canteen Read level", data: "account.alchemy.vials.85.level", target: 4}]}
  - {stage: "Mid W7", label: "Unlock every vial", note: "Unlock by dropping the vial's item in the cauldron, once (ladder r2: 86). 3 locked", source: "Griffy 2025-11-02 Sn28VbELcLw 01:04:42", date: "2025-11-02",
     drivers: [{name: "Ball Pickle Jar level", data: "account.alchemy.vials.41.level", target: 1}, {name: "Shipinabottle level", data: "account.alchemy.vials.84.level", target: 1},
               {name: "Spiked Drink level", data: "account.alchemy.vials.86.level", target: 1}]}
  - {stage: "Late W7", label: "Max vials 60 -> 65", note: "Each maxed vial adds vial mastery (+2% to all vials) (ladder r3; step counts my read)", source: "Nocturne 2023-08-20 0WwgOEjn99s 00:24:06", date: "2023-08-20"}
```
<!-- STAGES:END -->
