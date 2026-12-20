---
name: basketball
description: Basketball: state, how it works, links, plan, today
---
# Basketball

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: Basketball
- Planner: NONE (nothing checks this yet)
- Creator rows: 0
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 9 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Hoops shop upgrades bought as points come in (Damage, Coins, Class EXP, Skill Efficiency, no caps)"
coverage: none   # AutoReview lists the shop only; creator 'hoops' hits are the Catching minigame, not Swishy Hoops (Nocturne 2022-05-01 V0gyVLIuARk 00:04:38 Goldric quest; Griffy 2022-01-11 DVEDOI-S0nE achievement)
ladder:
  - {tier: 1, target: "All 4 upgrades unlocked (done: 80/100/20/117)", source: "Toolbox (parser)", date: "2026-11-28"}
  - {tier: 2, target: "my read: cheapest-gain first: Class EXP (cost 3), Damage (8), then Coins (403), Skill Eff (2,345)", source: "my_read", date: "2026-11-28"}
objective: {rung: 2, now: "high score 26, 317 total points", target: null, eta_days: null}
check: {cadence: weekly, who: "UNASSIGNED", look_at: "highscores.minigameHighscores hoops upgrades"}
buffs: []   # minigame, low priority
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "In game: check spendable hoops points; spend on Class EXP (3) and Damage (8)", stat: "class exp / dmg", gain_pct: null, unblocks: [], source: "my_read", active_min: 2, wait_hr: null, cost: null, urgent: false}
# gap: WAITING CREATOR: no creator coverage (Batch 3 search).
# Tips (Pulse): play minigames (darts, hoops) on web, less laggy (2026-09-12 3VlaPX_gLkA 00:18:10); do basketball while AFK on Beans (2026-09-23 dnZqHGimZd0 00:15:06), see [[zenith_market]].
# Fan (DigitalTQ 2025-12-01): Swishy Hoops = basketball with 3 lives, earns Ball Points for the shop.
# gap: upgrade order (rung 2) = my read, no creator order.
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
# T259 queue 96 stages block. Stage tag per row = my read (no creator covers Swishy Hoops; AutoReview does not rate it here); rows from the approved GOAL ladder above
# Save 20261220T2226: high score 26, 380 total points; upgrades Damage Lv 105 (next 10), Coins Lv 105 (next 423), Class EXP Lv 20 (next 3), Skill Efficiency Lv 150 (next 3,005); all 4 unlocked
# Spendable points not in the parser (only total points)
# FLAGS for spec review (ladder not changed): r1 passed and its level list stale (80/100/20/117, now 105/105/20/150); r2 my read: Class EXP still Lv 20 at cost 3 since 11-28 while the others moved, so it may be capped (my read), and Damage cost is now 10 not 8; objective stale (317 total points, now 380); no creator coverage
stages:
  - {stage: "Early W6", label: "All 4 upgrades unlocked (done: 80/100/20/117)", note: "Ladder r1", source: "Toolbox (parser)", date: "2026-11-28",
     drivers: [{name: "Skill Efficiency unlocked (last unlock, 200 pts)", data: "account.highscores.minigameHighscores[name=hoops].upgrades.3.unlocked", target: true}, {name: "Total hoops points", data: "account.highscores.minigameHighscores[name=hoops].totalPoints"}, {name: "Hoops high score", data: "account.highscores.minigameHighscores[name=hoops].score"}]}
  - {stage: "Mid W6", label: "my read: cheapest-gain first: Class EXP (cost 3), Damage (8), then Coins (403), Skill Eff (2,345)", note: "Ladder r2, my read, no creator order", source: "my_read", date: "2026-11-28",
     drivers: [{name: "Class EXP level", data: "account.highscores.minigameHighscores[name=hoops].upgrades.2.level"}, {name: "Damage level", data: "account.highscores.minigameHighscores[name=hoops].upgrades.0.level"}, {name: "Coins level", data: "account.highscores.minigameHighscores[name=hoops].upgrades.1.level"}, {name: "Skill Efficiency level", data: "account.highscores.minigameHighscores[name=hoops].upgrades.3.level"}]}
```
<!-- STAGES:END -->
