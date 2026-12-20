---
name: post_office
description: Post Office: state, how it works, links, plan, today
---
# Post Office

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: Post Office
- Planner: model/postoffice.py
- Creator rows: 0
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 8 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # low tier (Griffy F/D, 2022-24); a few boxes feed live goals
goal: "Flag only: every character's card says when they have PO points; Zack spends them (Zack 2026-11-28)"
coverage: sourced
ladder:
  - {tier: 1, target: "Potion Package 400 on every character (+30s Cranium duration)", source: "Griffy", date: "2025-06-07"}   # yCkTzQzeLn8 00:01:32
  - {tier: 2, target: "Core boxes 400, Scurvy/Gaming 800 (Box of Gosh), new points into Myriad Crate", source: "history 2026-11-14", date: "2026-11-14"}
  - {tier: 3, target: "Myriad Crate toward 100K (AutoReview), slow burn", source: "AutoReview", date: "2026-11-28"}
objective: {rung: 1, now: "Tacular 183, Matic/Naut/Topher/Tachio 0", target: "400 each", eta_days: null}
check: {cadence: daily, who: "every character (own boxes)", look_at: "PO points available -> flag on that card, no spend advice"}
buffs: []
triggers:
  - {when: "a character has PO points", do: "spend on the lowest rung box on their card"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Potion Package to 400 on Tacular, Matic, Naut, Topher, Tachio", stat: "Cranium duration", gain_pct: null, unblocks: [], source: "Griffy 2025-06-07 yCkTzQzeLn8", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Allocate fishing boxes before taking fishing print samples", stat: "prints", gain_pct: null, unblocks: [], source: "Griffy 2026-03-27 0qlwJ8Qm-4w", active_min: 1, wait_hr: null, cost: null, urgent: false}
# Owner: every character, flag only (Zack 2026-11-28). Ladder kept as reference if he asks. Griffy skip: PO reset (event drop).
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
- Zemo boxes (11-14): core 400, Scurvy/Gaming 800, Myriad 1,000; new points to Myriad. 11-21 rule: just say when a character has points.

<!-- STAGES:START -->
```yaml
# T250 queue 96 stages block. Stage tag per row = my read (no creator named stages; Griffy rates PO low, F/D tier); rows from the approved GOAL ladder above. Page is flag only (Zack spends points)
# Save 20261220T1548: 8 chars have every box maxed but Myriad Crate (546 to 4066 of 100K). Matic, Naut, Tachio have 8-9 boxes at 0 (Potion Package included) and 11.3K unspent points each
# FLAGS for spec review (ladder not changed): objective line stale (Tacular and Topher now at 400 Potion Package); r2 Scurvy/Gaming 800 already done on all 11 chars
# Myriad driver = Autistastic (highest Myriad, 4066) as the slow burn marker; target 100K = AutoReview per ladder r3
stages:
  - {stage: "Mid W7", label: "Potion Package 400 everywhere", note: "Ladder r1: +30s Cranium duration; open on Matic, Naut, Tachio", source: "Griffy 2025-06-07 yCkTzQzeLn8 00:01:32", date: "2025-06-07",
     drivers: [{name: "Matic Potion Package", data: "characters.7.postOffice.boxes.9.level", target: 400}, {name: "Naut Potion Package", data: "characters.8.postOffice.boxes.9.level", target: 400}, {name: "Tachio Potion Package", data: "characters.10.postOffice.boxes.9.level", target: 400}]}
  - {stage: "Mid W7", label: "Core boxes 400, Scurvy/Gaming 800", note: "Ladder r2 (Zack history 2026-11-14): Scurvy and Gaming at 800 on all 11; core boxes open only on Matic, Naut, Tachio (no single driver)", source: "Zack history 2026-11-14", date: "2026-11-14",
     drivers: [{name: "Matic unspent PO points", data: "characters.7.postOffice.unspentPoints"}, {name: "Tachio unspent PO points", data: "characters.10.postOffice.unspentPoints"}]}
  - {stage: "True Max", label: "Myriad Crate toward 100K", note: "Ladder r3 slow burn; Myriad gives base stats, efficiency and skill EXP", source: "Nocturne 2022-11-17 ngC28VobGpE 00:14:08", date: "2022-11-17",
     drivers: [{name: "Autistastic Myriad Crate", data: "characters.3.postOffice.boxes.20.level", target: 100000}]}
```
<!-- STAGES:END -->
