---
name: alchemy_cauldrons
description: Alchemy Cauldrons: state, how it works, links, plan, today
---
# Alchemy Cauldrons

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: world-2/cauldrons (guide L79)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/alchemy.py
- Creator rows: 204
- Findings: none
- Checklist: [[alchemy_cauldrons]] / [[alchemy_bubbles]]: everyone in cauldrons with hard bubbles left. Cranium Cooking run to level pots and find last bubbles, then move people to liquids? Who sits where
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Every cauldron brewing and liquids never capped; liquid is the current bottleneck (Griffy 2026-11-07)"
coverage: partial   # audit 2026-11-28: r1 Griffy max speed 150; r2 Liquidvestment = Zack's call; r3 already Griffy
ladder:
  - {tier: 1, target: "Quicc cauldron brew speed 0 -> brewing (697M/716M, 0 attempts)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "Equinox Liquidvestment 5 -> 11", source: "Zack", date: "2026-11-16"}
  - {tier: 3, target: "Bleach cauldrons owned (Griffy S)", source: "Griffy", date: "2024-04-27"}
objective: {rung: 1, now: 0, target: null, eta_days: null}
check: {cadence: daily, who: "Autistocat", look_at: "brew speed per cauldron, liquids spent"}
buffs:
  - {source: "Cranium Cooking (liquid recovery)", world: 2, owned: true, now: null, next: null, owner: "Autistocat"}
triggers:
  - {when: "a cauldron shows brew speed 0", then: "assign a brewer"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Put a character on the Quicc cauldron", stat: "bubble unlock", gain_pct: null, unblocks: [], source: "my_read", active_min: 1, wait_hr: null, cost: null, urgent: true}
  - {kind: routine, do: "Spend most liquid daily", stat: "liquids", gain_pct: null, unblocks: [], source: "Griffy", active_min: 2, wait_hr: null, cost: null, urgent: false}
# owner Cat (Zack 2026-11-27). Quicc brewer = active task quicc_brew, importance 1.
# audit 2026-11-28: r1 Quicc brew speed: Griffy 2025-11-14 4nwsLYYOjtI 00:40:09 (cauldron maxes: speed 150, new bubble 125, boost 100). Pulse 2026-09-20 DWEVaYI4iWA 00:32:45 busy brewing only if behind in alchemy.
# audit 2026-11-28: r2 Equinox Liquidvestment 5 -> 11: Zack's plan, no creator claim (kept as Zack).
# GAP: no creator claim on Liquidvestment level target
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
# T259 queue 96 stages block. Stage tag per row = my read (no creator names cauldron stages; AutoReview does not rate it here); rows from the approved GOAL ladder above
# Save 20261220T2226: no character brewing in any of the 4 cauldrons (brew speed 0 on Power, Quicc, High-IQ, Kazam); Quicc progress 697M / 716M, 0 attempts; boosts all Lv 163; liquids Water 93,623 / 93,624 (capped), others 66.8K / 78.1K, 55.9K / 68.5K, 63.2K / 64.3K; Liquidvestment 11/11
# Bleach owned = my read from the capacity breakdown: liquid cauldron 1 is Dragonic (300%), 2-4 show 150% Bleach
# FLAGS for spec review (ladder not changed): r1 not met and now wider (brew speed 0 on all 4 cauldrons, not just Quicc); r2 passed (Liquidvestment 11 of 11); r3 looks passed (all 4 liquid cauldrons bleached, Water Dragonic, my read); goal says liquids never capped but Water is at cap
stages:
  - {stage: "Late W6", label: "Quicc cauldron brew speed 0 -> brewing (697M/716M, 0 attempts)", note: "Ladder r1", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Quicc brew speed", data: "account.alchemy.cauldrons.quicc.brewSpeed.value"}, {name: "Quicc progress", data: "account.alchemy.cauldrons.quicc.progress"}, {name: "Quicc next bubble req", data: "account.alchemy.cauldrons.quicc.req"}, {name: "Power brew speed", data: "account.alchemy.cauldrons.power.brewSpeed.value"}]}
  - {stage: "Early W7", label: "Equinox Liquidvestment 5 -> 11", note: "Ladder r2; Zack's plan, no creator claim", source: "Zack", date: "2026-11-16",
     drivers: [{name: "Liquidvestment level", data: "account.equinox.upgrades[name=Liquidvestment].lvl", target: 11}, {name: "Water Droplets now", data: "account.alchemy.liquids.0"}, {name: "Water Droplets cap", data: "account.alchemy.liquidCauldrons.0.maxLiquid"}]}
  - {stage: "Mid W7", label: "Bleach cauldrons owned (Griffy S)", note: "Ladder r3; owned read from the capacity breakdown = my read", source: "Griffy", date: "2024-04-27",
     drivers: [{name: "Liquid cauldron 1 Bleach/Dragonic %", data: "account.alchemy.liquidCauldrons.0.maxLiquidBreakdown.tree.1.children.1.children.0.value"}, {name: "Liquid cauldron 2 Bleach %", data: "account.alchemy.liquidCauldrons.1.maxLiquidBreakdown.tree.1.children.1.children.0.value"}, {name: "Liquid cauldron 3 Bleach %", data: "account.alchemy.liquidCauldrons.2.maxLiquidBreakdown.tree.1.children.1.children.0.value"}, {name: "Liquid cauldron 4 Bleach %", data: "account.alchemy.liquidCauldrons.3.maxLiquidBreakdown.tree.1.children.1.children.0.value"}]}
```
<!-- STAGES:END -->
