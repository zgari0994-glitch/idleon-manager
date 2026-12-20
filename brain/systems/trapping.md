---
name: trapping
description: Trapping: state, how it works, links, plan, today
---
# Trapping

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistacular
- Toolbox: tools/traps (guide L31); world-3/traps (guide L100)
- AutoReview: Trapping
- Planner: NONE (nothing checks this yet)
- Creator rows: 586
- Findings: none
- Open gaps: 32: Is trapping worth it, W3 auto-grab every 24h (Trapper Drone?), trap setup + what to target
- Checklist: [[trapping]]
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder            # critters feed vials + anvil tab 4 (Penguins); "vials vs trapping" open
goal: "Nature traps on every character, critters routed to vials and anvil, a 24h set-and-forget loop"
coverage: partial   # audit 2026-11-28: 3 rungs dated Griffy; GAP 32 stays
ladder:
  - {tier: 1, target: "Nature traps on all 11 characters", source: "Griffy", date: "2026-09-27"}
  - {tier: 2, target: "150,000 bunnies for Dung Beetles", source: "Griffy", date: "2026-11-07"}
  - {tier: 3, target: "Penguins stock for Anvil Tab 4", source: "Griffy", date: "2026-09-27"}
objective: {rung: 1, now: null, target: 11, eta_days: null}   # trap types per char need traps drill-in
check: {cadence: daily, who: "Autistacular", look_at: "traps ready, reset long traps (Royal 40h / Wooden 5d)"}
buffs:
  - {source: "Call Me Ash bubble (trap efficiency)", world: 2, owned: null, now: null, next: null, owner: "Autistocat"}
triggers:
  - {when: "vial critter cost covered", then: "Cat levels the vial (feed alchemy_vials)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Put Nature traps on every character missing one", stat: "critter gain", gain_pct: null, unblocks: [alchemy_vials, anvil], source: "Griffy", active_min: 10, wait_hr: 24, cost: null, urgent: false}
# GAP 32: worth-it + Trapper Drone auto-grab unsourced; Autistotle shows 8 -> 0 traps in AutoReview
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
# T252 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above, then guidance claims
# Save 20261220T1548: 10 of 11 chars run box 6 (Royal, per Toolbox traps.ts via model/trapplan.py) on Tuttle (Tachio on Froge); Totle runs box 3 with quantity 0 = EXP-only traps. Critter counts = storage chest only
# FLAGS for spec review (ladder not changed): r1 "Nature traps on all 11" does not match the save (Royal on 10; the save does not show which box number Nature traps are); r2 passed (377.7K bunnies vs 150K); objective rung 1 now = null
stages:
  - {stage: "Early W6", label: "Nature traps on every character", note: "Ladder r1: every character equipped with their own Nature traps; trap box type read per character", source: "Griffy 2026-09-27 GgGwaPlW90M 00:43:34", date: "2026-09-27",
     drivers: [{name: "Tacular trap box type", data: "account.traps.5.0.trapType"}, {name: "Totle trap box type", data: "account.traps.6.0.trapType"}, {name: "Tachio trap box type", data: "account.traps.10.0.trapType"}]}
  - {stage: "Mid W7", label: "150K bunnies, then Dung Beetles", note: "Ladder r2: stock 150,000 bunnies (Lustre weapons, Lord of the Hunt) before switching traps to Dung Beetles", source: "Griffy 2026-11-07 __0_dvPFI_E 00:56:34", date: "2026-11-07",
     drivers: [{name: "Bunnies in storage", data: "account.storage.list[rawName=Critter7].amount", target: 150000}, {name: "Dung Beetles in storage", data: "account.storage.list[rawName=Critter8].amount"}]}
  - {stage: "Mid W7", label: "Penguins for Anvil Tab 4", note: "Ladder r3: Penguins feed Anvil Tab 4 and two more gear pieces (no count given)", source: "Griffy 2026-09-27 GgGwaPlW90M 00:45:56", date: "2026-09-27",
     drivers: [{name: "Penguins in storage", data: "account.storage.list[rawName=Critter6].amount"}]}
  - {stage: "Late W7", label: "Meaty Traps", note: "Meaty Traps need Jade Scarabs and 1,000 salts each (salt name unclear in the captions); count per trap not given", source: "Griffy 2026-11-07 __0_dvPFI_E 00:56:52", date: "2026-11-07",
     drivers: [{name: "Jade Scarabs in storage", data: "account.storage.list[rawName=Critter8A].amount"}]}
```
<!-- STAGES:END -->
