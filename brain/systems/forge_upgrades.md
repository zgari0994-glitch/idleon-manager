---
name: forge_upgrades
description: Forge Upgrades: state, how it works, links, plan, today
---
# Forge Upgrades

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: world-1/anvil (guide L69); world-1/forge (guide L70)
- AutoReview: Smithing
- Planner: NONE (nothing checks this yet)
- Creator rows: 0
- Findings: none
- Open gaps: 24: Siege Breaker forge AFK: which map (Zack guesses Green Mushrooms) + how it works
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 11 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # bars for anvil, armor, vials
goal: "Forge capacity up (Griffy S tier); all 6 forge upgrades already maxed, 16/16 slots"
coverage: sourced
ladder:
  - {tier: 1, target: "Forge Stamp 100 -> 240 (+34.29% cap now)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Arcade Bonus 26 forge capacity 0 -> 101", source: "AutoReview", date: "2026-11-28"}
  - {tier: 3, target: "Godshard Ore card 5 -> 7 stars, Beeg Beeg Forge 1 -> 5", source: "AutoReview", date: "2026-11-28"}
  - {tier: 4, target: "Capacity keeps rising: forge cap is S tier, new bars and Godshard/Dreadlo vials need more", source: "Griffy", date: "2025-01-02"}   # 6Xx0tTVFLBE 00:09:47
objective: {rung: 1, now: 100, target: 240, eta_days: null}   # forge stamp level; cap 2.09M
check: {cadence: weekly, who: "UNASSIGNED", look_at: "python3 tools/lookup.py forge_upgrades"}
buffs: []
triggers:
  - {when: "a new bar tier is needed (anvil tab 4, Lustre set)", then: "raise its forge slot count"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Level Forge Stamp toward 240", stat: "forge cap", gain_pct: null, unblocks: [], source: "AutoReview", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: routine, do: "Check every character's thread/bar production in forge", stat: "bars", gain_pct: null, unblocks: [], source: "Griffy", active_min: 5, wait_hr: null, cost: null, urgent: false}   # GgGwaPlW90M 00:14:14
# owner: none (Zack 2026-11-28, raised only when needed). gap: open gap 24 Siege Breaker forge AFK map; forge stamp cost not shown.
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
# T252 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: all 6 forge upgrades maxed (16/16 slots, costToMaxAll 0); ore cap 185M of a 2B ceiling (oreCapacity breakdown max)
# Forge Stamp = StampC10 (stamps.misc.9), matched by its cap %: 41.05% at 130 vs ladder 34.29% at 100 (my read). Its maxLevel reads 130 now, so 240 is gated
# FLAGS for spec review (ladder not changed): r1 objective stale (100 -> now 130, max 130); r3 Godshard card reads 4 of 6 max stars (ladder says 5 -> 7) and Beeg Beeg Forge reads x243 in the cap breakdown (ladder says 1 -> 5)
stages:
  - {stage: "Late W7", label: "Forge Stamp 100 -> 240", note: "Ladder r1: +34.29% cap at 100", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Forge Stamp level", data: "account.stamps.misc.9.level", target: 240}, {name: "Forge Stamp max level now", data: "account.stamps.misc.9.maxLevel"}]}
  - {stage: "Late W7", label: "Arcade forge capacity 0 -> 101", note: "Ladder r2: Arcade Bonus 26 (+% Forge Capacity); only buyable while in rotation", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Arcade 26 forge capacity level", data: "account.arcade.shop.26.level", target: 101}]}
  - {stage: "True Max", label: "Godshard card 7 stars, Beeg Beeg Forge 5", note: "Ladder r3", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Godshard card stars", data: "account.cards.Godshard.stars", target: 7}, {name: "Beeg Beeg Forge multiplier (cap breakdown)", data: "account.forge.oreCapacity.breakdown.tree.0.value"}]}
  - {stage: "True Max", label: "Capacity keeps rising", note: "Ladder r4: forge cap is S tier; new bars and Godshard/Dreadlo vials need more", source: "Griffy 2025-01-02 6Xx0tTVFLBE 00:09:47", date: "2025-01-02",
     drivers: [{name: "Ore capacity", data: "account.forge.oreCapacity.value"}, {name: "Ore capacity ceiling", data: "account.forge.oreCapacity.breakdown.max"}]}
```
<!-- STAGES:END -->
