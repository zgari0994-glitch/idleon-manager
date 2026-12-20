---
name: statues
description: Statues: state, how it works, links, plan, today
---
# Statues

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistabish, Autistastic, Autisticles, Autistomatic
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: Statues
- Planner: model/statues.py
- Creator rows: 365
- Findings: none
- Open gaps: 14: Onyx base bonus 3 -> 7: what it means and what to do | 15: Demon Genie card row says 'minimum 3 star' but shows 6 -> 7: what is it really (6 star is max?)
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Pull Kachow (Lv 27) up to the pack (240+) and keep every statue climbing; statues multiply damage, drop, skill power account-wide"
coverage: partial
ladder:
  - {tier: 1, target: "Kachow 27 -> Onyx: 100K statue quest pays 10,000 Kachow per character; deposit 20K to Onyx it first, hold the rest until deposit multipliers (Onyx count, Skinny 0 Cal) are up, then dump", source: "Griffy a027FWpMQbc @00:06:53-00:07:50", date: "2023-08-24"}
  - {tier: 2, target: "Startue Exp bubble 171 -> 240", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Onyx Lantern artifact 4 -> 7", source: "Toolbox", date: "2026-11-27"}
  - {tier: 4, target: "Statues 700-800 range via Double Ain't Nothing legend talent", source: "Pulse", date: "2026-09-25"}
objective: {rung: 1, now: 27, target: 240, eta_days: null}
check: {cadence: daily, who: "Autisticles", helpers: ["Autistabish", "Autistastic", "Autistomatic"]   # farmers on their own cards
, look_at: "statue turn-ins (farmed by AFK chars)"}
buffs:
  - {source: "Meritocracy: all statues 1.5x", world: 0, owned: false, now: "not active", next: "vote when on ballot", owner: "Autistronaut"}
  - {source: "Smiley Statue (event shop)", world: 0, owned: false, now: 0, next: 1, owner: ""}
triggers:
  - {when: "Meritocracy statue bonus on the ballot", then: "vote it (Pulse WlOf805X5uI @00:07:29, 2026-11-03)"}
  - {when: "drop rate >= 30x", then: "start Marble statue progression (Griffy 2026-11-07)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Finish Monolith 3 (loot 100K statues, 10,000 Kachow each): Ticles, Totle, Matic, Naut, Topher; Tachio Monolith not started", stat: "Kachow", gain_pct: null, unblocks: [], source: "save 20261128T0256 + Griffy 2023-08-24", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Deposit 20K Kachow to Onyx it, hold the rest until deposit multipliers are up", stat: "Kachow Lv", gain_pct: null, unblocks: [], source: "Griffy 2023-08-24", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Level Startue Exp bubble 171 -> 240", stat: "statue exp", gain_pct: null, unblocks: [], source: "Toolbox", active_min: 2, wait_hr: null, cost: null, urgent: false}
# owner Ticles (Zack 2026-11-27); farmers (Bish, Tastic, Matic) keep their statue jobs on their own cards.
# GAP: Kachow rule is Griffy 2023 only; Onyx 2x / +10% deposit is fan (DigitalTQ, gameslikefinder)
# Tastic AFK line says "Dragon Statue 4 -> 150" but Dragon Statue is already Lv 187: AFK line is stale.
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)
- Kachow is extremely rare: get it from the 100K statue quest, Onyx with 20K, hold the rest for multiplied deposits (Griffy 2023-08-24).
- Late-game benchmark is statues in the 800-900 range (Pulse 2026-11-10). Statue week is worth voting in Meritocracy (Pulse 2026-11-03).

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)
# gap: WAITING CREATOR: Kachow rule Griffy 2023 only; Onyx mechanics fan-only (Batch 3 search).

<!-- STAGES:START -->
```yaml
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above, then guidance claims
# Save 20261220T1548: 31 of 32 statues onyx (Coral not), 29 zenith (not Kachow, Spelunky, Coral); top levels Speed 478, Power 448; lowest Kachow 36, Coral 38, Spelunky 138; Dragon 202
# Double Aint Enough (legend talent 5, the Double Ain't Nothing row) reads 5 of 5; Pulse 2026-09-25 UrAwekQpjOE 00:03:34 says 6 with the research node
# FLAGS for spec review (ladder not changed): r1 passed (Kachow is onyx, Lv 36); objective now 27 is stale (36)
stages:
  - {stage: "Late W6", label: "Kachow to Onyx, then up to the pack", note: "Ladder r1: 100K statue quest pays 10,000 Kachow per character; deposit 20K to onyx it, hold the rest for deposit multipliers; objective 240", source: "Griffy 2023-08-24 a027FWpMQbc 00:06:53", date: "2023-08-24",
     drivers: [{name: "Kachow onyx", data: "account.statues.5.onyxStatue", target: true}, {name: "Kachow level", data: "account.statues.5.level", target: 240}]}
  - {stage: "Early W7", label: "Startue Exp bubble 240", note: "Ladder r2", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Startue Exp bubble level", data: "account.alchemy.bubbles.kazam.2.level", target: 240}]}
  - {stage: "Mid W7", label: "Onyx Lantern artifact tier 7", note: "Ladder r3: Onyx statues give 2.30x now", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Onyx Lantern tier", data: "account.sailing.artifacts.30.acquired", target: 7}]}
  - {stage: "Late W7", label: "Dragon Statue 800", note: "Dragon statue multiplies every statue; farm W4 golems in the hole for it", source: "Pulse 2026-11-10 rsgOxkgDcNg 00:00:32", date: "2026-11-10",
     drivers: [{name: "Dragon statue level", data: "account.statues.29.level", target: 800}]}
  - {stage: "Practical Max", label: "Statues 700-800 via Double Ain't Nothing", note: "Ladder r4: statue drops in bundles; Pulse S tier", source: "Pulse 2026-09-25 UrAwekQpjOE 00:03:34", date: "2026-09-25",
     drivers: [{name: "Double Aint Enough level", data: "account.legendTalents.talents.5.level", target: 5}, {name: "Power statue level", data: "account.statues.0.level", target: 700}]}
```
<!-- STAGES:END -->
