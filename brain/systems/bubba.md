---
name: bubba
description: Bubba (W1 clicker): state, how it works, links, plan, today
---
# Bubba (W1 clicker)

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: UNASSIGNED
- Toolbox: none mapped
- AutoReview: not rated
- Planner: NONE (nothing checks this yet)
- Creator rows: 0
- Findings: none
- Open gaps: 1: No AutoReview section: needs goals, upgrade order, daily steps
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 9 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # Build Rate 28% -> construction, Total DMG 42%, Soul Gain 14% -> worship, Critter 14% -> trapping, XP 11.2%, All Kills 2.8%, Atom Cost -4.2%
goal: "Keep Bubba's slices spent and climb Megaflesh tiers (each tier multiplies all Bubba bonuses)"
coverage: partial   # Pulse 2026-09-11 Bubba tech (gifts, Smoker, point split, hard-break rule); no full upgrade order
ladder:
  - {tier: 1, target: "Buy levels each check. Keep half your gifts for the end-of-run spam, spend the other half on hourly clicks (emulsify Joy, click, swap to Hustle, open 1 gift). Smoker is the push but be conservative: clicks 4h+. Gifts 1 + 5, never drop 1", source: "Pulse", date: "2026-09-11"}   # rLwW3ZGz5bE 00:08:06, 00:09:36, 00:09:51; fan (gameslikefinder): always save Open Gifts, overridden
  - {tier: 2, target: "Don't rush Megaflesh: level first (Mindful max, Hustle/Savvy even, Joy 5-15, RZ to 120), then Megaflesh 6 Salmon at 459T and emulsify Hustle", source: "Pulse + Toolbox (parser)", date: "2026-09-11"}   # rLwW3ZGz5bE 00:06:15, 00:09:23 (clicking Megaflesh too early = hard break)
  - {tier: 3, target: "Megaflesh 7 Golden (all Bubba bonuses 1.60x)", source: "Toolbox (parser)", date: "2026-11-28"}
  - {tier: 4, target: "Santa's Little Helper triples Bubba bonuses; needs Pot of Gold + Best Friend Bubba packs first (older 2026-02-14: clicker option does not affect Bubba)", source: "Griffy + Pulse", date: "2026-10-28"}   # Griffy 8C9vFwK6bUg 00:29:11; Pulse PWk2JH4H7MU 00:06:13-00:06:42
objective: {rung: 2, now: "3.24T slices, 13.6B/min; Megaflesh lv5 next costs 459T", target: "459T", eta_days: 23}   # my read: (459T-3.24T)/13.6B per min, no other spending
now_path: "bubba.upgrades[*].realLV|sum"
check: {cadence: daily, who: "Autistopher", look_at: "bubba.meatSlices vs upgrades[].cost; in game: Gem Shop Santa's Little Helper + Pot of Gold + Best Friend Bubba packs, coins unlocked?"}
buffs:
  - {source: "Santa's Little Helper", world: null, owned: null, now: null, next: "3x Bubba bonuses", owner: "account"}   # ownership not in parser
triggers:
  - {when: "meatSlices >= 459T", then: "buy Megaflesh 6 (Salmon), then emulsify Hustle"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy the 12 affordable upgrades now (Dice Roll 1.4B, Buyer Grin 2.6B, Bargain 9.1B, Charisma 10B, Great Meat 20B, 2nd Slice 67B, 1st Slice 104B, Happi Boi 117B, Good Meat 444B, Super Chart 661B, More Sides unlock 956B, Smoker/Open Gift 2.9T). Guard: before coins unlock, cap First Slice + Good Meat at ~10 points (Pulse 00:05:46)", stat: "slices/min + bonuses", gain_pct: null, unblocks: [], source: "my_read (parser costs) + Pulse 2026-09-11 cap", active_min: 3, wait_hr: null, cost: "3.24T slices", urgent: false}
  - {kind: routine, do: "Levels first, don't rush Megaflesh (459T, ~23 days): Mindful max, Hustle/Savvy even, Joy 5-15, RZ to 120", stat: "", gain_pct: null, unblocks: [], source: "Pulse 2026-09-11 rLwW3ZGz5bE 00:06:15, 00:09:23", active_min: null, wait_hr: null, cost: null, urgent: false}
# Creator rule of thumb (Pulse 2026-09-11 rLwW3ZGz5bE 00:09:06): you can hard-break Bubba for months by misusing Smoker, picking wrong gifts (Beach Ball), or clicking Megaflesh too early.
# Context: Bubba resets every 24-48h at this account level (Pulse 2026-11-12 6sAjlzBW2sk 00:21:52).
# GAP: no full creator upgrade order and no exact Megaflesh readiness point (Pulse points to Tango's guide on his Discord, Discord tier). Santa's Little Helper + packs + coins unlocked: in-game check. Task 2 settled 2026-11-28.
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
# gap: WAITING CREATOR: no full upgrade order / Megaflesh point (Batch 3 search).
