---
name: islands
description: Islands: state, how it works, links, plan, today
---
# Islands

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-2/islands (guide L83)
- AutoReview: Islands
- Planner: model/islands.py
- Creator rows: 109
- Findings: none
- Open gaps: 26: Which islands benefit from drop rate (Tastic owns islands)
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Hold bottles for Fractal (570), never spend on Rando; collect trash for island stamps"
coverage: sourced
ladder:
  - {tier: 1, target: "Collect trash, buy missing island stamps first (Golden Sixes)", source: "Griffy", date: "2026-09-21"}
  - {tier: 2, target: "Unlock Fractal: 570 bottles", source: "data", date: "2026-11-28"}
  - {tier: 3, target: "Shimmer weekly points -> skill efficiency", source: "Griffy", date: "2026-04-23"}
now_path: "islands.bottles"
objective: {rung: 2, now: "512 / 570 bottles, +9/day", target: "570", eta_days: 7}
check: {cadence: weekly, who: "Autistastic", look_at: "bottles, trash, Shimmer points"}
buffs: []
triggers:
  - {when: "bottles >= 570", then: "unlock Fractal (my read, Zack 2026-11-28: he saves candy, so Griffy's candy reason to skip does not apply)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Collect trash; buy any missing island stamp", stat: "stamps", gain_pct: null, unblocks: [], source: "Griffy 2026-09-21 KHuU392EW-4 00:58:30", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: routine, do: "Spend weekly Shimmer points on skill efficiency", stat: "skill eff", gain_pct: null, unblocks: [], source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:15:16", active_min: 3, wait_hr: null, cost: null, urgent: false}
# Trash shop costs: Golden Sixes Stamp 80, Bribe set 135, Garbage Gain 202, Stat Wallstreet 300, Filthy Damage book 450, Trash Tuna Nametag 1500
# GAP: trash balance not in parser ('acquired' field meaning unclear)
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
# Save 20261220T1548: all 6 islands unlocked (Fractal included), 162 bottles (+9/day), Fractal 47 Nothing hours, 3 Shimmer points unspent, Shimmer Skill Eff +2%
# FLAGS for spec review (ladder not changed): r1 passed (all 4 island stamps owned: Golden Sixes 131, Stat Wallstreet 70, Amplestample 44, Skelefish 22); r2 passed (Fractal unlocked), objective line stale (512 / 570 bottles); goal "hold bottles for Fractal" no longer applies
# Island stamp drivers = stamp rawNames from the Trash shop rows (StampA38, A39, B32, B47)
stages:
  - {stage: "Late W6", label: "Island stamps first", note: "Ladder r1: collect trash, buy missing island stamps before duplicates (Golden Sixes first)", source: "Griffy 2026-09-21 KHuU392EW-4 00:58:30", date: "2026-09-21",
     drivers: [{name: "Golden Sixes Stamp level", data: "account.stamps.combat.37.level"}, {name: "Stat Wallstreet Stamp level", data: "account.stamps.combat.38.level"}, {name: "Amplestample Stamp level", data: "account.stamps.skills.31.level"}, {name: "Skelefish Stamp level", data: "account.stamps.skills.46.level"}]}
  - {stage: "Early W7", label: "Unlock Fractal (570 bottles)", note: "Ladder r2; never spend bottles on Rando (Griffy 2026-04-23 kD7KZ5zX6Ss 00:15:16)", source: "data", date: "2026-11-28",
     drivers: [{name: "Islands unlocked", data: "account.islands.islandsUnlocked", target: 6}, {name: "Fractal unlocked", data: "account.islands.list.5.unlocked", target: true}]}
  - {stage: "Mid W7", label: "Shimmer points -> skill efficiency", note: "Ladder r3: weekly Shimmer challenge points into skill efficiency first, artifacts multiply it later", source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:15:16", date: "2026-04-23",
     drivers: [{name: "Shimmer Skill Eff bonus %", data: "account.islands.list.4.shop.6.bonus"}, {name: "Shimmer points unspent", data: "account.islands.list.4.shimmerCurrency"}]}
  - {stage: "True Max", label: "Fractal to 40,000 hours", note: "Pulse: push Fractal Island to 40K; it was his Sneaking mastery 8 -> 9 breakpoint", source: "Pulse 2026-11-16 glvAam8Mol8 00:01:44", date: "2026-11-16",
     drivers: [{name: "Fractal Nothing hours", data: "account.islands.list.5.hoursAfk", target: 40000}]}
```
<!-- STAGES:END -->
