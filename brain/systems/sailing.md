---
name: sailing
description: Sailing: state, how it works, links, plan, today
---
# Sailing

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-5/sailing (guide L121)
- AutoReview: Sailing
- Planner: model/sailing.py
- Creator rows: 432
- Findings: sailing_plan
- Checklist: [[sailing]]: captains reviewed, when to trade, how to get a ship to 300 for the buff, right boats/captains/islands
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Artifact find until the missing artifacts and tiers are reachable (Zack 2026-11-26)"
coverage: partial   # audit 2026-11-28: r1-r3 artifact find priority Pulse + Griffy; which artifacts = AutoReview
ladder:
  - {tier: 1, target: "Find the 4 missing: Fang of the Gods, Nomenclature, Me First Dollar, Bloodclot", source: "AutoReview", date: "2026-11-27"}
  - {tier: 2, target: "18 artifacts at tier 4 -> 5 (Gummy Orb, Fury Relic, Weatherbook, Crystal Steak...)", source: "AutoReview", date: "2026-11-27"}
  - {tier: 3, target: "tier 5 -> 6 (11 at 5, 8 at 6)", source: "AutoReview", date: "2026-11-27"}
objective: {rung: 1, now: "37/41 found", target: "41/41", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "captain shop vs Griffy advice, trades, boat upgrades, boat->island sends"}
buffs:
  - {source: "x1 artifact find levers (card ranks them); summoning Teal: Monty 1.59x, Jojo 1.7x, Mr. K 1.81x artifact find", world: 6, owned: false, now: null, next: null, owner: "Autistocat"}
triggers:
  - {when: "Teal summoning artifact-find battles won", then: "re-run odds; recheck which missing artifact is reachable"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Daily captain shop/trades/boat upgrades per the card", stat: "artifact find", gain_pct: null, unblocks: [], source: "Griffy + Toolbox", active_min: 5, wait_hr: null, cost: null, urgent: false}
# Boat 400 out of reach for now (Zack 2026-11-26). 20 boats, 1 at 300
# audit 2026-11-28: r1 Missing 4 artifacts: no creator claim on Fang of the Gods / Nomenclature / Me First Dollar / Bloodclot by name. Pulse 2026-09-02 oRTdKQdYJv0 00:17:20 (The More G7: +1.3x artifact find, first of four points S). Order = AutoReview.
# audit 2026-11-28: r2-r3 artifact tiers 4 -> 5 -> 6: Griffy 2026-09-21 KHuU392EW-4 01:08:20 (prioritize sailing speed + artifact chance); Griffy 2026-02-21 jvcxwsBebQI 00:01:31 (Research unlocks Transcendent tier). Per-artifact order = my read.
# GAP: no creator order for the 4 missing artifacts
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
- Autisticles card: read boat/captain assignments, confirm vs artifact targets, say only what changes; captain swaps from verified info only (Toolbox formulas). Goal: artifacts only, as efficiently as possible; accepts short slowdowns (new captain from 1) if better overall.

<!-- STAGES:START -->
```yaml
# T257 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview rates Sailing Late W7, tier 18, next Practical Max); rows from the approved GOAL ladder above
# Save 20261220T1548: 40 of 41 artifacts found (Bloodclot 0); tiers 17 at 4, 15 at 5, 8 at 6, 0 at 7; Fang of the Gods / Nomenclature / Me First Dollar found at 4; boat A artifact find 1,843% before captain; transcendent tier unlocked (Research)
# FLAGS for spec review (ladder not changed): r1 3 of 4 passed (only Bloodclot left); objective stale (40/41, not 37/41); r2 count stale (17 at tier 4 now, not 18; the 4 named still at 4); r3 counts stale (15 at 5, 8 at 6, not 11/8); ladder has no rung for the tier 7 (Verisimilitude) Pulse names 2026-10-19
stages:
  - {stage: "Late W7", label: "Find the last missing artifact: Bloodclot", note: "Ladder r1; tier 0 = not found. Artifact find levers (Pulse 11-16: Black Star, ballot week)", source: "AutoReview", date: "2026-11-27",
     drivers: [{name: "Bloodclot tier", data: "account.sailing.artifacts[name=Bloodclot].acquired"}, {name: "Artifact find chance, boat A before captain", data: "account.sailing.boats.0.artifactChance.additiveNoCaptain"}]}
  - {stage: "Late W7", label: "Artifacts at tier 4 -> 5 (Gummy Orb, Fury Relic, Weatherbook, Crystal Steak...)", note: "Ladder r2; Griffy 09-21 sailing speed + artifact chance first", source: "AutoReview", date: "2026-11-27",
     drivers: [{name: "Gummy Orb tier", data: "account.sailing.artifacts[name=Gummy_Orb].acquired", target: 5}, {name: "Fury Relic tier", data: "account.sailing.artifacts[name=Fury_Relic].acquired", target: 5}, {name: "Weatherbook tier", data: "account.sailing.artifacts[name=Weatherbook].acquired", target: 5}, {name: "Crystal Steak tier", data: "account.sailing.artifacts[name=Crystal_Steak].acquired", target: 5}]}
  - {stage: "Practical Max", label: "Artifacts at tier 5 -> 6", note: "Ladder r3; Research unlocks the Transcendent tier (Griffy 02-21)", source: "AutoReview", date: "2026-11-27",
     drivers: [{name: "Transcendent tier unlocked", data: "account.research.transcendentArtifactsUnlocked"}]}
```
<!-- STAGES:END -->
