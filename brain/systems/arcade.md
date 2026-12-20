---
name: arcade
description: Arcade: state, how it works, links, plan, today
---
# Arcade

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-2/arcade-shop (guide L82)
- AutoReview: Arcade
- Planner: model/arcade.py
- Creator rows: 221
- Findings: none
- Open gaps: 23: Arcade Bonus 0 11 -> 101: how, is it possible
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Spend balls on S/A tier shop bonuses only, skip F tier"
coverage: sourced
ladder:
  - {tier: 1, target: "Spend 292 balls on S tier (Tab 1 talent points first)", source: "Griffy", date: "2025-01-02"}
  - {tier: 2, target: "Spirit Reindeer companion: 2x gold ball shop bonuses (0 -> 1)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "First omega ball -> S tier bonus", source: "Pulse", date: "2026-10-21"}
now_path: "arcade.balls"
now_op: "<="
objective: {rung: 1, now: 292, target: 0, eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "balls 292, gold 47, cosmic 53"}
buffs:
  - {source: "gold ball multi", world: 2, owned: true, now: 3.18, next: null, owner: "Autisticles"}
triggers:
  - {when: "Pulse posts updated arcade tier list", then: "replace Griffy 2025 ladder"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Dump balls into Tab 1 talent points bonus", stat: "talent pts", gain_pct: null, unblocks: [], source: "Griffy", active_min: 2, wait_hr: null, cost: null, urgent: false}
# Base Damage (bonus 0, Lv 11) is Griffy F tier: stop buying it. Tier list is ~11 months old.
# lookup shows "?" for every shop name (parser has bonusName/effect): lookup bug.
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
# T259 queue 96 stages block. Stage tag per row = my read (no creator names Arcade stages; AutoReview does not rate it here); rows from the approved GOAL ladder above, then Pulse 11-11 omega picks
# Save 20261220T2226: 80 balls, 2,600 gold balls, 83 cosmic, 20 omega; gold ball multi 7.70x; 1,217 total shop levels; Tab 1 Talent Pt row Lv 0, Base Damage row Lv 11; Spirit Reindeer acquired; Research XP Lv 31, Multikill per Tier Lv 59, Cooking Speed Lv 102
# The parser has no per-row super/omega flag, so the omega row has no targets
# FLAGS for spec review (ladder not changed): r1 objective stale (292 balls now 80) and the Tab 1 Talent Pt row it names first is still Lv 0; tier list is Griffy 2025-01, Pulse 11-11 now ranks omega/super picks (ladder trigger "Pulse posts updated tier list" met); r2 passed (Spirit Reindeer acquired); r3 passed (20 omega balls owned), which rows got them not readable; check line stale (gold 47, cosmic 53)
stages:
  - {stage: "Late W6", label: "Spend 292 balls on S tier (Tab 1 talent points first)", note: "Ladder r1; Griffy tier list ~2025-01", source: "Griffy", date: "2025-01-02",
     drivers: [{name: "Arcade balls", data: "account.arcade.balls"}, {name: "Tab 1 Talent Pt row level", data: "account.arcade.shop.16.level"}, {name: "Base Damage row level (Griffy F tier)", data: "account.arcade.shop.0.level"}]}
  - {stage: "Early W7", label: "Spirit Reindeer companion: 2x gold ball shop bonuses (0 -> 1)", note: "Ladder r2", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Spirit Reindeer acquired", data: "account.companions.list[name=Spirit_Reindeer].acquired"}, {name: "Gold ball multi", data: "account.arcade.goldBallMulti.value"}, {name: "Gold balls", data: "account.arcade.goldBalls"}]}
  - {stage: "Late W7", label: "First omega ball -> S tier bonus", note: "Ladder r3; Pulse 11-11: Research EXP best omega, then Multikill and Cooking speed", source: "Pulse", date: "2026-11-11",
     drivers: [{name: "Omega balls", data: "account.arcade.omegaBalls"}, {name: "Research XP row level", data: "account.arcade.shop.63.level"}, {name: "Multikill per Tier row level", data: "account.arcade.shop.8.level"}, {name: "Cooking Speed row level", data: "account.arcade.shop.28.level"}]}
```
<!-- STAGES:END -->
