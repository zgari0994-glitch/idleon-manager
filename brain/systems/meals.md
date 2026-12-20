---
name: meals
description: Meals: state, how it works, links, plan, today
---
# Meals

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- GOAL: Meals [independent] rung 1/5: now not in save (last written: 25/74 meals ribboned, lowest rank 4, highest 19) -> Yumi Peachring ribbon to T20 first. Next: Combine shelf ribbons and place on Yumi Peachring (T20), then cauliflower T8-9 [Griffy]
- Owners: Autiszemo
- Toolbox: world-4/cooking (guide L110)
- AutoReview: Cooking
- Planner: model/cooking.py
- Creator rows: 646
- Findings: none
- Open gaps: 5: Which meals get ribbons and when
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent       # rides on cooking; my read
goal: "Ribbons on the meals that matter, all meals 150 then 180"
coverage: partial   # T1-2 sourced 2026-11-28 (Batch 3), T3 my read
ladder:
  - {tier: 1, target: "Yumi Peachring ribbon to T20 first", source: "Griffy 2026-08-03 ypb7kpQov30 @08:21; Griffy 2026-04-23 kD7KZ5zX6Ss @40:27; Pulse 2026-09-07 Cultyk6dIVA @03:42", date: "2026-11-28"}
  - {tier: 2, target: "cauliflower ribbon T8-9 (attack speed), then cannoli (worship points) and giga chip (research XP)", source: "Griffy 2026-10-16 yxgmoZQ59mY @57:11; Griffy 2026-04-23 kD7KZ5zX6Ss @40:46; Griffy 2026-02-21 jvcxwsBebQI @10:08", date: "2026-11-28"}
  - {tier: 3, target: "then speed meals (Egg, Turkey)", source: "my_read", date: "2026-11-28"}
  - {tier: 4, target: "74/74 meals at 150", source: "Toolbox", date: "2026-11-27"}
  - {tier: 5, target: "74/74 meals at 180", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: "25/74 meals ribboned, lowest rank 4, highest 19", target: null, eta_days: null}
check: {cadence: daily, who: "Autiszemo", look_at: "ribbon shelf (18 queued), combine two ribbons into a higher one (Griffy 2026-10-28)"}
buffs:
  - {source: "timed: daily ribbons (talent 133, grimoire 32, sushi 20)", world: 4, owned: true, now: null, next: null, owner: "Autiszemo"}
triggers:
  - {when: "shelf has 2 of the same ribbon", then: "combine and place on Yumi Peachring until T20, then cauliflower"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Combine shelf ribbons and place on Yumi Peachring (T20), then cauliflower T8-9", stat: "meal cooking speed", gain_pct: null, unblocks: [cooking], source: "Griffy", active_min: 3, wait_hr: null, cost: null, urgent: false}
# GAP 5 closed 2026-11-28 (Griffy/Pulse order). Remaining gap: speed meals placement after cannoli/giga chip, my read
# CHECK IN GAME: which meal holds the rank 19, is cauliflower T8+
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)
- Yumi Peachring = strongest meal, first T20 (Griffy 2026-04-23, 2026-08-03; Pulse 2026-09-07 "hard focus").
- Cauliflower T8-9 = attack speed done (Griffy 2026-04-23 @40:46, 2026-07-29 _maMoJLg6YE @1:11:59).
- Cannoli (worship points) and giga chip (research XP) next (Griffy 2026-10-16 @57:11, 2026-02-21 @10:08).
- Fan source skipped: gameslikefinder.com ribbon tier list (2026-06-07).

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)
# gap: WAITING CREATOR: Egg/Turkey speed meals after cannoli/giga chip.

<!-- STAGES:START -->
```yaml
# T250 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview has meals under Cooking at Mid W7 tier 10, next tier Late W7); rows from the approved GOAL ladder above
# Ribbon read = account.grimoire.ribbons slot 28 + meal index (slots 0-27 = shelf). Checked on save 20261220T1548: rank counts match cookingMastery.ribbons exactly (33 ribboned, highest 19, lowest 4)
# T251 (A: Zack 12-20 "Approve"): no ribbons as drivers; the ribbons lists set the creator order for brain.adapt_ribbons (reminder line + meals page list)
# Save: Yumi Peachring 19, Cauliflower 15, Cannoli 9, Giga Chip 11, Egg 12, Turkey 12
# Ladder r2 target "cauliflower T8-9" already passed (15): flagged for spec review, ladder not changed. r4/r5 (74 meals at 150/180) are counts, no driver (cooking page carries the plate cap)
stages:
  - {stage: "Mid W7", label: "Yumi Peachring ribbon to T20", note: "Combine shelf ribbons and put them on Yumi Peachring first, to T20 (ladder r1)", source: "Griffy 2026-08-03 ypb7kpQov30 08:21", date: "2026-08-03",
     ribbons: [{meal: "Yumi Peachring", target: 20}]}
  - {stage: "Mid W7", label: "Cauliflower, then Cannoli + Giga Chip", note: "Cauliflower ribbon T8-9 (attack speed), then Cannoli (worship points) and Giga Chip (research EXP) (ladder r2)", source: "Griffy 2026-10-16 yxgmoZQ59mY 57:11", date: "2026-10-16",
     ribbons: [{meal: "Cauliflower", target: 9}, {meal: "Cannoli"}, {meal: "Giga Chip"}]}
  - {stage: "Late W7", label: "Speed meals", note: "Then ribbons on the speed meals, Egg and Turkey (ladder r3, my read: no creator source)", source: "my read", date: "2026-11-28",
     ribbons: [{meal: "Egg"}, {meal: "Turkey of Thank"}]}
  - {stage: "Mid W7", label: "74 meals at 150", note: "Every meal to 150 (ladder r4)", source: "Toolbox", date: "2026-11-27"}
  - {stage: "Late W7", label: "74 meals at 180", note: "Every meal to 180 (ladder r5)", source: "Toolbox", date: "2026-11-27"}
```
<!-- STAGES:END -->
