---
name: printer
description: Printer: state, how it works, links, plan, today
---
# Printer

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles, Autistomatic, Autistronaut, Autiszemo
- Toolbox: world-3/printer (guide L92); tools/sampling-companion (guide L239)
- AutoReview: Sampling
- Planner: model/printer.py
- Creator rows: 750
- Findings: none
- Checklist: [[printer]]: is it time to do The Print or near a threshold worth waiting for
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Samples near 90% size on the right items, refinery mats first (Griffy 2026-10-28)"
coverage: partial   # audit 2026-11-28: r2 Griffy keep oak + copper samples; r3 sample targets my_read; r1 already Griffy
ladder:
  - {tier: 1, target: "Island stamp to push sample size toward 90%", source: "Griffy", date: "2026-10-28"}
  - {tier: 2, target: "Oak Logs 4.42B -> 10B, Copper 1.34B -> 8B, Goldfish 111.85M -> 150M samples", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Spore Cap 1.44M -> 10M -> 20M, Fly 131M -> 454M", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: null, target: "90%", eta_days: null}
check: {cadence: daily, who: "every character (own prints)"   # Zack 2026-11-28: everyone handles their own prints
, look_at: "per-char slots; take new samples early, don't wait for pending bonuses"}
buffs:
  - {source: "Royal Sampler ~lv11, Skilled Dimwit (prayers)", world: 3, owned: null, now: null, next: null, owner: "every_character"}
  - {source: "Warriors Rule bubble", world: 2, owned: true, now: 765, next: 950, owner: "Autistocat"}
triggers:
  - {when: "sample size buff gained", then: "resample top refinery mats"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Resample refinery monster drops on Wind Walker", stat: "refinery mats", gain_pct: null, unblocks: [refinery], source: "Griffy", active_min: 5, wait_hr: null, cost: null, urgent: false}
# The Print timing question (checklist) not answered yet
# audit 2026-11-28: r2 Oak/Copper samples: Griffy 2026-03-27 0qlwJ8Qm-4w 00:44:15 (keep copper on miners, oak on log chars); Griffy 2026-04-23 kD7KZ5zX6Ss 00:17:18 (Elemental Sorcerer for logs). Goldfish + 10B/8B targets = my read.
# audit 2026-11-28: r3 Spore Cap / Fly targets: only old undated early-game Griffy print notes; my read.
# GAP: no creator sample-size targets for Goldfish, Spore Cap, Fly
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
# Save 20261220T1548: sample size (printerSample) 142.3 on 9 chars, 124.8 on Zemo + Cat, 89.8 on Tachio; Tachio's 2 print slots are Blank. Sample values below = active slot 10 (first active print)
# Items: OakTree = Oak Logs, Copper, Fish1 = Goldfish, Grasslands1 = Spore Cap, Bug1 = Fly (game raw names)
# FLAGS for spec review (ladder not changed): r2 all passed (Oak 1.17T vs 10B on Cat, Copper 1.98T vs 8B on Tastic, Goldfish 26.7B vs 150M on Zemo); r3 Fly passed (27.8B vs 454M on Ticles), Spore Cap past 10M, 13.5M of 20M; r1 objective now = null
stages:
  - {stage: "Late W6", label: "Sample size toward 90%", note: "Ladder r1: island stamp moves sample size toward 90%; only Tachio is under", source: "Griffy 2026-10-28 C2oiRVIpmq8 00:03:56", date: "2026-10-28",
     drivers: [{name: "Tachio sample size %", data: "characters.10.printerSample", target: 90}, {name: "Zemo sample size %", data: "characters.0.printerSample", target: 90}]}
  - {stage: "Early W7", label: "Oak 10B, Copper 8B, Goldfish 150M", note: "Ladder r2: keep copper on miners, oak on log chars (Griffy 2026-03-27 0qlwJ8Qm-4w 00:44:15); targets my read", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Cat Oak Logs sample", data: "account.printer.1.10.value", target: 10000000000}, {name: "Tastic Copper sample", data: "account.printer.3.10.value", target: 8000000000}, {name: "Zemo Goldfish sample", data: "account.printer.0.10.value", target: 150000000}]}
  - {stage: "Mid W7", label: "Spore Cap 20M, Fly 454M", note: "Ladder r3 (targets my read): Spore Cap 10M -> 20M, Fly 131M -> 454M", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Totle Spore Cap sample", data: "account.printer.6.10.value", target: 20000000}, {name: "Ticles Fly sample", data: "account.printer.2.10.value", target: 454000000}]}
  - {stage: "Late W7", label: "Print every refinery input", note: "Sample sand, cereals, lenses, fibers, giga frogs, flies, wispy woods and flutes so the refinery runs forever; Tachio's slots are empty", source: "Pulse 2026-10-31 6JgdYbiEKus 00:04:06", date: "2026-10-31",
     drivers: [{name: "Tacular print slot 2 item", data: "account.printer.5.11.item"}, {name: "Tachio print slot 1 item", data: "account.printer.10.10.item"}]}
```
<!-- STAGES:END -->
