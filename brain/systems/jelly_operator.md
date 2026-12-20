---
name: jelly_operator
description: Jelly Operator: state, how it works, links, plan, today
---
# Jelly Operator

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/jelly-operator (guide L173)
- AutoReview: Jelly Operator
- Planner: model/w7minis.py
- Creator rows: 157
- Findings: none
- Open gaps: 18: Pink Jellyfish unlock: what it takes | 21: Unlock plan + who unlocks it
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Unlock all 8 cells (3/8 now); each lock is a Research level gate (Research Lv 41)"
coverage: partial   # audit 2026-11-28: r1-r3 Pulse (organelle, Cell Mutilation, mitochondria meta); research numbers = game data
ladder:
  - {tier: 1, target: "Buy Organelle Cell Cultivation 0/1 (314K, affordable: 11.3M bloodcells)", source: "Toolbox", date: "2026-11-28"}
  - {tier: 2, target: "Research 41 -> 42 (Organelle cell), 45-53 (Cell Mutilation, Immuno Weakening, Critical Status, Feverizer, Bloodletting II)", source: "Toolbox", date: "2026-11-28"}
  - {tier: 3, target: "Research 55/64/75/82 for Immunoid, Virus, Mitochondria, Gigacyst", source: "Toolbox", date: "2026-11-28"}
objective: {rung: 1, now: "3/8 cells", target: "4/8", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "3 daily operations, bloodcells vs cheapest OK upgrade"}
buffs:
  - {source: "Bloodcell multi 41.8x: upgrades 13.7, event shop 2, DPS record 1.39", world: 7, owned: true, now: "41.8x", next: null, owner: "Autisticles"}
triggers:
  - {when: "Research level rises (Totle)", then: "re-check which jelly locks opened"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Buy Organelle Cell Cultivation now, then cheapest OK upgrades (Cell Biology 840K, Bloodletting I 1.07M, Daily Transfusion 7/20 1.53M)", stat: "bloodcells", gain_pct: null, unblocks: [], source: "Toolbox", active_min: 2, wait_hr: null, cost: "314K", urgent: true}
# GAP 18 (Pink Jellyfish unlock) + 21 (unlock plan) still open; no creator upgrade order, cheapest-first is my read
# audit 2026-11-28: r1 Organelle Cell Cultivation: Pulse 2026-09-18 Clh4jktUs48 00:07:07 (organelle boosts adjacent cell speed + DPS, keep cells together).
# audit 2026-11-28: r2 Research 41-53: Pulse 2026-10-16 wL0qRyP7GGU 00:02:33 (Cell Mutilation = best doubler by far); Pulse 2026-09-18 1r5m4CvmZ-0 00:01:01 (Cellular Warfare multiplies all cell damage).
# audit 2026-11-28: r3 Immunoid/Virus/Mitochondria/Gigacyst: Pulse 2026-10-31 _wJJ9siUFLk 00:21:00 (meta board 9 plasmids, 3 organelles, 2 mitochondria); Pulse 2026-10-21 WBhBkFer4bc 00:18:58 (Viral Injection ~4th, Strongroid better now). Research level gates = game data.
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
# T254 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: Research 55; cells unlocked 4 of 8 (Amoeba, Plasmid, Ribosome, Organelle); Organelle Cell Cultivation bought; Cell Mutilation 3/20, Immuno Weakening 1, Critical Status 1, Feverizer 2/6, Bloodletting II 13; Immunoid Cell Cultivation 0/1 (gate Research 55 open, cost 489M vs 6.69B bloodcells on hand)
# Research gates (lvReq) = game data; creator claims per rung in the GOAL audit lines (Pulse 2026-09-18, 10-16, 10-21, 10-31)
# FLAGS for spec review (ladder not changed): r1 passed (Organelle bought); r2 passed (Research 55, all five r2 upgrades bought); objective stale (4/8 cells, not 3/8; Research 55, not 41)
stages:
  - {stage: "Early W7", label: "Buy Organelle Cell Cultivation", note: "Ladder r1; organelle boosts adjacent cell speed + DPS, keep cells together (Pulse 2026-09-18)", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Organelle Cell Cultivation level", data: "account.jellyOperator.upgrades.14.level", target: 1}]}
  - {stage: "Mid W7", label: "Research 42 and 45-53 upgrades (Cell Mutilation, Immuno Weakening, Critical Status, Feverizer, Bloodletting II)", note: "Ladder r2; Cell Mutilation = best doubler by far (Pulse 2026-10-16)", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Research level", data: "account.research.researchLevel", target: 53}, {name: "Cell Mutilation level", data: "account.jellyOperator.upgrades.15.level"}, {name: "Bloodletting II level", data: "account.jellyOperator.upgrades.19.level"}]}
  - {stage: "Late W7", label: "Research 55/64/75/82 for Immunoid, Virus, Mitochondria, Gigacyst", note: "Ladder r3; meta board 9 plasmids, 3 organelles, 2 mitochondria (Pulse 2026-10-31)", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Research level", data: "account.research.researchLevel", target: 82}, {name: "Bloodcells", data: "account.jellyOperator.bloodcells"}, {name: "Immunoid unlocked", data: "account.jellyOperator.cells.4.unlocked", target: true}, {name: "Virus unlocked", data: "account.jellyOperator.cells.5.unlocked", target: true}, {name: "Mitochondria unlocked", data: "account.jellyOperator.cells.6.unlocked", target: true}, {name: "Gigacyst unlocked", data: "account.jellyOperator.cells.7.unlocked", target: true}]}
```
<!-- STAGES:END -->
