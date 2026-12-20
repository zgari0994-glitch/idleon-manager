---
name: cooking
description: Cooking: state, how it works, links, plan, today
---
# Cooking

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autiszemo
- Toolbox: world-4/cooking (guide L110)
- AutoReview: Cooking
- Planner: model/cooking.py
- Creator rows: 646
- Findings: none
- Open gaps: 4: Cooking mastery ranks need a source (what to take, order) | 5: Which meals get ribbons and when | 6: Card says cooking needs a lot but gives no plan: needs speed levers ranked by current values + steps
- Checklist: [[cooking]]: a cooking goal (speed), what Zemo does daily to improve it, mastery points, ladle reserve vs Equinox
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
```yaml
status: APPROVED   # Zack 2026-11-30 cooking bottleneck thread (replaces 2026-11-28 block)
role: independent       # my read: no direct POW link; Cookies/Woahtermelon/Tempura/Singing Seed are Spelunking meals
goal: "All 74 meals to max level (180), because total meal levels drive Blood Marrow and every meal bonus"
coverage: partial
# MECHANICS (save 20261130T1316 + wiki/Toolbox/Pulse):
# - Meal level cost depends on level only, ~x15 per level up to 110 (8.2e94 at 110). At 111 it jumps to 2.12e134 (~40 orders):
#   kitchens cannot push a 111 meal. Fan sources call this "110 hell" (Google AI summary of reddit, 2026-11-30); save confirms the jump.
# - What a kitchen must produce for one level = (levelCost - amount) x cookReq. Newest meals have huge cookReq (Divorce Cake 1e66).
# - No Meal Left Behind (Jade Emporium, Toolbox wiki): every 24h the LOWEST meal gets +1 Lv, only on days you play.
#   Capped at 150 (patch 2026-10-16, Pulse NEQ-qRLEfC4 00:05:39). Past 150 = cooking speed + Blue Jellyfish ladles (map not reached).
# - Kitchen upgrades (idleon.wiki): Speed = meal cooking time; Fire = new-recipe fire levels; Luck = new-recipe chance.
#   All recipes unlocked -> Fire and Luck do nothing now. Each kitchen's Speed uses its own spice (K1 Grasslands ... K10 Smokey Lake).
#   Cabbage: +5% cooking speed per 10 total kitchen upgrade levels (Fire levels count).
# - Ladle = 1 hour of cooking time (idleon.wiki). Held for the Equinox dream (brain/reserves.yaml, 100K).
# - 2026-11-30 finding: all 10 kitchens were on Egg (111, walled), so kitchen output leveled nothing. Old task "keep Egg on a kitchen" retired.
ladder:
  - {tier: 1, target: "Every meal to 111 (14 below on 11-30: Divorce Cake 67 ... MrLoin Steak 110): kitchens on the cheapest next levels + NMLB on the lowest", source: "Toolbox", date: "2026-11-30"}
  - {tier: 2, target: "All 74 meals at 150 (NMLB cap; past 111 only NMLB moves them at current speed)", source: "Pulse", date: "2026-10-16"}
  - {tier: 3, target: "Plate cap 120 -> 180 (Causticolumn +70, Lore ch6 +30, Supreme Head Chef +20, Papa Blob +10, Geustloaf +10, Menagerie 21 +10)", source: "wiki", date: "2026-11-30"}
  - {tier: 4, target: "74 meals at 180: cooking speed + Blue Jellyfish ladles once that map is reached", source: "Toolbox", date: "2026-11-30"}
objective: {rung: 1, now: 60, target: 74, eta_days: null}   # meals at 111+ (60 of 74 on 11-30)
check: {cadence: daily, who: "Autiszemo", look_at: "play daily (NMLB), kitchens on the 10 cheapest next levels, every spice into Speed, ladles held for Equinox"}
buffs:
  - {source: "Kitchen Speed upgrades (each kitchen's own spice)", world: 4, owned: true, now: null, next: null, owner: "Autiszemo"}
  - {source: "Burned Mello meal (+40%/lv meal speed, x2 at Farming 50, x3 at 100) - 109 on 11-30, one of the cheap ones", world: 4, owned: true, now: 109, next: 111, owner: "Autiszemo"}
  - {source: "Ribbons on Ratatouey / Durian Fruit / Dango (Lower Kitchen Costs, all Tier 0 on 11-30)", world: 4, owned: true, now: 0, next: 1, owner: "Autiszemo"}
  - {source: "Menagerie unlock 21: +10 max cooking LV (29.75M Lumi)", world: 7, owned: false, now: 0, next: 1, owner: "Autisticles"}
triggers:
  - {when: "Equinox dream bought", then: "ladle reserve lifts: ladles go to the cheapest meal levels / mastery"}
  - {when: "all 74 meals at 111", then: "kitchens have nothing cheap left: NMLB carries meals, kitchens on meal-speed meals"}
  - {when: "Blue Jellyfish map reached", then: "re-plan ladles (Pulse: daily jelly ladles, split vs stack unconfirmed)"}
  - {when: "lowest meal at 150", then: "NMLB done: cooking speed is the only lever"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Point all 10 kitchens at the cheapest meal levels shown on the card (never a meal at 111: the cost wall)", stat: "meal levels", gain_pct: null, unblocks: [meals], source: "Toolbox", active_min: 2, wait_hr: null, cost: null, urgent: true}
  - {kind: routine, do: "Play every day: No Meal Left Behind levels the lowest meal +1 only on days you play", stat: "meal levels", gain_pct: null, unblocks: [meals], source: "wiki", active_min: 1, wait_hr: null, cost: null, urgent: true}
  - {kind: multiplier, do: "Spend every spice on kitchen Speed (each kitchen uses its own spice); no Fire or Luck, all recipes are unlocked", stat: "meal cooking speed", gain_pct: null, unblocks: [meals], source: "wiki", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Next ribbons: Ratatouey and Durian Fruit (cheaper kitchen upgrades), then Burned Mello and Egg (meal speed)", stat: "kitchen costs", gain_pct: null, unblocks: [meals], source: "my_read", active_min: 1, wait_hr: null, cost: null, urgent: false}
# GAP: AutoReview counts 1,061 NMLB triggers for 3,168 levels (~3/trigger); wiki says +1/day. Unresolved.
# GAP: Pulse 2026-11-29 cooking video ("out of hell, you just need ladles") not ingested yet.
# GAP: mastery rank picks (gap 4) still unsourced.
# older: Griffy 2026-11-07 __0_dvPFI_E 00:14:08 Turkey toward a power-of-ten breakpoint (his account; walled at 111 on ours).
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

## History and lessons (moved from Project memory 2026-11-21; dated state is history, live data wins)
- 11-16: mastery factored in, but no mastery picks until a creator source and a choosing method exist.

<!-- STAGES:START -->
```yaml
# T250 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview has Cooking at Mid W7 tier 10, next tier Late W7); rows from the approved GOAL ladder above
# Save 20261220T1548: 68 of 74 meals at 111 (ladder objective said 60 on 11-30). Below 111: Woahtermelon 107, Cookies 103, Divorce Cake 97, Singing Seed 98, Tasty Treat 96, Giga Chip 94
# r2 (all 74 at 150) and r4 (all 74 at 180) have no driver: they are counts over 74 meals, not one data path
# Ladder r3 says plate cap 120 -> 180, but the save reads max meal level 150: flagged for spec review, ladder not changed
stages:
  - {stage: "Mid W7", label: "Every meal to 111", note: "Kitchens on the cheapest next meal levels, No Meal Left Behind lifts the lowest meal +1 a day you play (ladder r1). 6 meals left, all Spelunking-era meals", source: "Toolbox", date: "2026-11-30",
     drivers: [{name: "Woahtermelon level", data: "account.cooking.meals.68.level", target: 111}, {name: "Cookies level", data: "account.cooking.meals.69.level", target: 111},
               {name: "Singing Seed level", data: "account.cooking.meals.70.level", target: 111}, {name: "Tasty Treat level", data: "account.cooking.meals.71.level", target: 111},
               {name: "Giga Chip level", data: "account.cooking.meals.72.level", target: 111}, {name: "Divorce Cake level", data: "account.cooking.meals.73.level", target: 111}]}
  - {stage: "Mid W7", label: "All 74 meals at 150", note: "No Meal Left Behind cap is 150; past 111 only NMLB moves meals at current speed (ladder r2)", source: "Pulse 2026-10-16 NEQ-qRLEfC4 00:05:39", date: "2026-10-16"}
  - {stage: "Late W7", label: "Plate cap to 180", note: "Causticolumn +70, Lore ch6 +30, Supreme Head Chef +20, Papa Blob +10, Geustloaf +10, Menagerie 21 +10 (ladder r3)", source: "wiki", date: "2026-11-30",
     drivers: [{name: "Max meal level (plate cap)", data: "account.cooking.mealMaxLevel", target: 180}]}
  - {stage: "Late W7", label: "All 74 meals at 180", note: "Cooking speed + Blue Jellyfish ladles once that map is reached (ladder r4)", source: "Toolbox", date: "2026-11-30"}
```
<!-- STAGES:END -->
