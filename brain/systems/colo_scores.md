---
name: colo_scores
description: Colo Scores: state, how it works, links, plan, today
---
# Colo Scores

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: none (AutoReview does not rate it)
- Planner: NONE (nothing checks this yet)
- Creator rows: 0
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 10 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Run W5 + W6 Colosseums for golden food drops, stockpile tickets for expensive late entries"
coverage: partial
ladder:
  - {tier: 1, target: "Stockpile tickets (W6 entry ~30 tickets)", source: "Griffy", date: "2026-11-07"}   # done: Zack has a big stockpile 2026-11-28   # __0_dvPFI_E 00:58:55
  - {tier: 2, target: "Farm W5 + W6 colos for golden foods", source: "Griffy", date: "2026-07-19"}   # aUdMKlRf_v4 00:25:30
objective: {rung: 2, now: null, target: null, eta_days: null}   # spend tickets on W5/W6
now_path: "currencies.ColosseumTickets.totalAmount"
check: {cadence: weekly, who: "unassigned", look_at: "coloHighscores (W1 462K, W2 1.30M, W3 9.67M, W4 90.7M, W5 23.8M, W6 256M)"}
buffs: []
triggers:
  - {when: "tickets >= 30", then: "spend on W6 colo for golden food"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Spend tickets on W6 (and W5, lagging at 23.8M) for golden food", stat: "golden food", gain_pct: null, unblocks: ["golden_food"], source: "Griffy", active_min: 2, wait_hr: null, cost: null, urgent: false}
# my read: W5 score (23.8M) is below W4 (90.7M), the one lagging; worth a run if a W5 golden food is still missing.
# gap: which golden foods drop where not in creator rows. Tickets now mapped: currencies.ColosseumTickets.totalAmount (2026-11-28).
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
# T259 queue 96 stages block. Stage tag per row = my read (no creator names Colosseum stages; AutoReview does not rate it here); rows from the approved GOAL ladder above
# Save 20261220T2226: 207 Colosseum tickets; high scores W1 503K, W2 1.30M, W3 9.67M, W4 90.7M, W5 (molten) 26.7M, W6 (whimsical) 269M
# FLAGS for spec review (ladder not changed): r1 passed (207 tickets, W6 entry ~30); check line stale (W5 23.8M and W6 256M, now 26.7M and 269M); objective has no target; which golden food drops where still not in creator rows
stages:
  - {stage: "Late W6", label: "Stockpile tickets (W6 entry ~30 tickets)", note: "Ladder r1", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Colosseum tickets", data: "account.currencies.ColosseumTickets.totalAmount", target: 30}]}
  - {stage: "Early W7", label: "Farm W5 + W6 colos for golden foods", note: "Ladder r2; W5 lagging behind W4 is my read", source: "Griffy", date: "2026-07-19",
     drivers: [{name: "W5 colo high score", data: "account.highscores.coloHighscores[name=molten].score"}, {name: "W6 colo high score", data: "account.highscores.coloHighscores[name=whimsical].score"}, {name: "W4 colo high score", data: "account.highscores.coloHighscores[name=astro].score"}]}
```
<!-- STAGES:END -->
