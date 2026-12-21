---
name: slab
description: Slab: state, how it works, links, plan, today
---
# Slab

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistabish
- Toolbox: world-5/slab (guide L125)
- AutoReview: Slab
- Planner: model/slab.py
- Creator rows: 95
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Easy missing Slab items to the next 100 (1,600): Slabo bonuses + Jade Coin Magnetism scale per item"
coverage: sourced
ladder:
  - {tier: 1, target: "1,600 items (Slabo bonuses per 100)", source: "Griffy", date: "2026-09-21"}
  - {tier: 2, target: "Easy grabs: new fish, cheap catching tool, marbles, Bone Meal, Icebreaker", source: "Griffy", date: "2026-10-28"}
  - {tier: 3, target: "Quest items: Walupiggy Treasure Hunts 1-4, Royal Worm, Whattso, Worldo", source: "AutoReview", date: "2026-11-28"}
now_path: "looty.lootedItems"
objective: {rung: 1, now: "1,560 / 1,938 (357 missing)", target: "1,600", eta_days: null}
check: {cadence: weekly, who: "Autistabish", look_at: "looted count"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Grab 40 easy Slab items (fish, catching tool, marbles, Bone Meal, Icebreaker)", stat: "slab items", gain_pct: null, unblocks: [sailing, sneaking], source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:47:59", active_min: 20, wait_hr: null, cost: null, urgent: false}
# GAP: no "cheapest missing items" list in lookup (only AutoReview quest items)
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
# T264 queue 96 stages block. Stage tag per row = my read (no creator names slab stages); rows from the approved GOAL ladder above
# Save 20261220T2226: 1,620 / 1,983 looted, 361 missing; Marble Ore, Bonemeal, The Ice Breaker obtained; Frosty/Sparkly/Toasty/Wispy Marble (RGshard2-5) missing; Whattso Token obtained; Walupiggy Treasure Hunts 1-4 not done on anyone (Ticles mid Hunt 1); Worldo 1 in progress on Cat and Ticles
# FLAGS for spec review (ladder not changed): r1 passed (1,620 >= 1,600, next 100 = 1,700), objective stale (1,560/1,938); r2 "new fish" and "cheap catching tool" name no item; r2 missing marbles are W3-W6 Royal Guardian shards and Kingdom Expansion 3+ is not bought, so they may not be easy (my read); r3 "Royal Worm" matches no slab item name; quest-to-item link for r3 is my read
stages:
  - {stage: "Late W6", label: "Slab items to the next 100 (Slabo bonuses)", note: "Ladder r1", source: "Griffy", date: "2026-09-21",
     drivers: [{name: "Looted items", data: "account.looty.lootedItems", target: 1600}, {name: "Missing items", data: "account.looty.missingItems"}]}
  - {stage: "Late W6", label: "Easy grabs: marbles, Bone Meal, Icebreaker, fish, catching tool", note: "Ladder r2", source: "Griffy", date: "2026-10-28",
     drivers: [{name: "Frosty Marble", data: "account.looty.slabItems[rawName=RGshard2].obtained", target: true}, {name: "Sparkly Marble", data: "account.looty.slabItems[rawName=RGshard3].obtained", target: true}, {name: "Toasty Marble", data: "account.looty.slabItems[rawName=RGshard4].obtained", target: true}, {name: "Wispy Marble", data: "account.looty.slabItems[rawName=RGshard5].obtained", target: true}]}
  - {stage: "Late W6", label: "Quest items: Walupiggy Treasure Hunts 1-4, Royal Worm, Whattso, Worldo", note: "Ladder r3", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Ticles Treasure Hunt 1", data: "characters[name=Autisticles].questComplete.Walupiggy1", target: 1}, {name: "Ticles Treasure Hunt 4", data: "characters[name=Autisticles].questComplete.Walupiggy4", target: 1}, {name: "Cat Worldo 1", data: "characters[name=Autistocat].questComplete.Worldo1", target: 1}, {name: "Whattso Token", data: "account.looty.slabItems[rawName=NPCtoken18].obtained", target: true}]}
```
<!-- STAGES:END -->
