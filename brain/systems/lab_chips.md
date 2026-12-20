---
name: lab_chips
description: Lab Chips: state, how it works, links, plan, today
---
# Lab Chips

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: world-4/laboratory (guide L112)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/lab.py
- Creator rows: 623
- Findings: none
- Checklist: [[lab_chips]] / [[lab_jewels]] / [[lab_mainframe]]: what's missing, how to get there, blockers
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Own every chip worth slotting so each lab player runs its best chip (Griffy: farm a chip's mats before its rotation comes)"
coverage: partial   # audit 2026-11-28: r2 Griffy Omega chips each char; r3 Pulse conductive ok, grounded useless; r1 already Griffy
ladder:
  - {tier: 1, target: "Chocolatey Chip owned (statue/crystal farming)", source: "Griffy", date: "2026-11-07", done: true}   # DONE: 6 owned
  - {tier: 2, target: "Missing chips owned: Grounded Motherboard 0, Grounded Processor 0, Conductive Motherboard 0, Silkrode Nanochip 0", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Grounded Nanochip 10 -> 11, Conductive Nanochip 5 -> 6", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 2, now: "4 chip types at 0", target: "1+ each", eta_days: null}
check: {cadence: weekly, who: "Autistocat", look_at: "chip repo rotation (now idx 5,3,2), mats for the next missing chip"}
buffs:
  - {source: "Drop-rate chip: remove once DR passes 6x (Griffy 2026-10-16)", world: 4, owned: null, now: null, next: null, owner: "lab owner"}
triggers:
  - {when: "a missing chip enters rotation", then: "buy it that week; it takes a long time to come back (Griffy)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Check which missing chip is in rotation and stock its mats", stat: "lab", gain_pct: null, unblocks: [], source: "Griffy", active_min: 2, wait_hr: null, cost: null, urgent: false}
# GAP: which missing chips are worth slotting is unsourced; rotation index -> chip name mapping is my read, verify in game
# audit 2026-11-28: r2 Missing chips: Griffy 2026-04-23 kD7KZ5zX6Ss 00:07:05 (Omega Nanochip + Omega Motherboard on every character; buy weekly chips if spending).
# audit 2026-11-28: r3 Conductive Nanochip: Pulse 2026-09-23 sVgWWP15yak 00:04:07 (fine for live gains). Grounded Nanochip: Pulse 2026-09-03 Olbp48xYOWI 00:04:07 (defense, basically useless, only for the extra chip). Flag: Grounded 10 -> 11 is low value.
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
# Save 20261220T1548 field check vs playersChips: amount = slotted on players, repoAmount = spare in the repo, totalAmount = owned (both)
# Owned (slotted): Chocolatey Chip 7 (7); Grounded Motherboard 3 (0), Grounded Processor 4 (1), Conductive Motherboard 5 (0), Silkrode Nanochip 2 (1); Grounded Nanochip 12 (8), Conductive Nanochip 7 (4); repo rotation indexes 8, 5, 2
# r2: Omega Nanochip + Omega Motherboard on every character (Griffy 2026-04-23); r3: Conductive fine for live gains (Pulse 2026-09-23), Grounded basically useless, only for the extra chip (Pulse 2026-09-03)
# FLAGS for spec review (ladder not changed): r1 passed (marked done, 7 owned); r2 + r3 counts don't match the save: all four "missing" chips are owned (2-5) with Grounded and Conductive Motherboard 0 slotted, and r3's 10 / 5 match neither owned (12 / 7) nor slotted (8 / 4); objective stale ("4 chip types at 0")
stages:
  - {stage: "Late W6", label: "Chocolatey Chip owned (statue/crystal farming)", note: "Ladder r1, marked done", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Chocolatey Chip owned", data: "account.lab.chips.9.totalAmount", target: 1}]}
  - {stage: "Early W7", label: "Missing chips owned: Grounded Motherboard, Grounded Processor, Conductive Motherboard, Silkrode Nanochip", note: "Ladder r2; buy a missing chip the week it enters rotation (Griffy)", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Grounded Motherboard owned", data: "account.lab.chips.1.totalAmount", target: 1}, {name: "Grounded Motherboard slotted", data: "account.lab.chips.1.amount"}, {name: "Grounded Processor owned", data: "account.lab.chips.3.totalAmount", target: 1}, {name: "Conductive Motherboard owned", data: "account.lab.chips.6.totalAmount", target: 1}, {name: "Conductive Motherboard slotted", data: "account.lab.chips.6.amount"}, {name: "Silkrode Nanochip owned", data: "account.lab.chips.15.totalAmount", target: 1}, {name: "Chip repo rotation (indexes)", data: "account.lab.currentRotation"}]}
  - {stage: "Mid W7", label: "Grounded Nanochip 10 -> 11, Conductive Nanochip 5 -> 6", note: "Ladder r3; Grounded 10 -> 11 flagged low value in the GOAL audit", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Grounded Nanochip owned", data: "account.lab.chips.0.totalAmount", target: 11}, {name: "Conductive Nanochip owned", data: "account.lab.chips.5.totalAmount", target: 6}]}
```
<!-- STAGES:END -->
