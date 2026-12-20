---
name: bribes
description: Bribes: state, how it works, links, plan, today
---
# Bribes

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: world-1/bribes (guide L71)
- AutoReview: Bribes
- Planner: NONE (nothing checks this yet)
- Creator rows: 30
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 9 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # maintenance, Topher
goal: "All 41 bribes bought (all are permanent account boosts)"
coverage: sourced
ladder:
  - {tier: 1, target: "40/41 bought", source: "Toolbox (parser)", date: "2026-11-28"}   # done
  - {tier: 2, target: "41/41: The Art of the Flail (last one); the Art of the Bail came via Trash Island expeditions", source: "Griffy", date: "2026-10-28"}   # C2oiRVIpmq8 00:03:25
now_path: "bribes[state=bought]|len"
objective: {rung: 2, now: 40, target: 41, eta_days: null}
check: {cadence: weekly, who: "Autistopher", look_at: "bribes[].done (Maintenance job)"}
buffs: []   # maintenance system
triggers:
  - {when: "The Art of the Flail becomes buyable", then: "Topher buys it"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: unlock, do: "Buy The Art of the Flail now: available, 99,999,999 coins (2.75e33 owned)", stat: "+41 effect", gain_pct: null, unblocks: [], source: "save 20261128T0256", active_min: 1, wait_hr: null, cost: null, urgent: false}
# gap: none (Closed 2026-11-28: Flail is state 'available', price 99,999,999 coins vs 2.75e33 owned. Topher buys it NOW.)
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
# T252 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: 40 of 41 bought; #41 The Art of the Flail is "available" at 99,999,999 coins but its text is the game's "no more bribes" filler (queue 28, T65 runner adapter flags it as a placeholder)
# FLAG for spec review (ladder not changed): r2 "41/41: buy The Art of the Flail" points at a placeholder row, not a real bribe; GOAL task "buy it now" likely moot
stages:
  - {stage: "Late W6", label: "40/41 bought", note: "Ladder r1 (done); last real bribe = Loot Table Tampering", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Loot Table Tampering bought", data: "account.bribes.39.done", target: true}]}
  - {stage: "True Max", label: "41/41: The Art of the Flail", note: "Ladder r2; the Art of the Bail came via Trash Island expeditions", source: "Griffy 2026-10-28 C2oiRVIpmq8 00:03:25", date: "2026-10-28",
     drivers: [{name: "The Art of the Flail bought", data: "account.bribes.40.done", target: true}, {name: "The Art of the Flail state", data: "account.bribes.40.state"}]}
```
<!-- STAGES:END -->
