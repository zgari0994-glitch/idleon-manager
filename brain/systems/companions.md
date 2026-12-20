---
name: companions
description: Companions: state, how it works, links, plan, today
---
# Companions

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
goal: "Own the top creator pets: Doot (S), Rift Slug (A), Ancient Golem (A)"
coverage: partial   # tiers sourced; ownership = Zack (save has no pet data)
ladder:
  - {tier: 1, target: "Every base pet owned (Zack 2026-11-28; Toolbox raw copy carries no companion data, tournament block has no team)", source: "my_read", date: "2026-11-28"}   # done per Zack
  - {tier: 2, target: "Doot owned (S, early-to-late power, falls off endgame)", source: "Griffy", date: "2026-07-19"}   # 8C9vFwK6bUg 00:01:01
  - {tier: 3, target: "Rift Slug + Ancient Golem (A)", source: "Griffy", date: "2026-07-19"}
objective: {rung: 4, now: null, target: null, eta_days: null}   # special pets; rungs 1-3 done per Zack
# rung 4 (my read): special/event pets still missing, list from Zack until data exists
check: {cadence: weekly, who: "unassigned", look_at: "companions.list[].acquired"}
buffs: []
triggers:
  - {when: "new companion token", then: "spend on highest-tier unowned pet"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: qol, do: "Find a data source for owned pets (Toolbox companions page / separate companion doc)", stat: "data", gain_pct: null, unblocks: [], source: "my_read", active_min: 5, wait_hr: null, cost: null, urgent: false}
# gap: owned pets not in the pull at all (raw.data has no companion key; tournament matches/leaderboard empty, Gold division day 283).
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
# T259 queue 96 stages block. Stage tag per row = my read (no creator names companion stages; AutoReview does not rate it here); rows from the approved GOAL ladder above
# Save 20261220T2226: the parse now carries companion data (account.companions.list, 180 entries, 68 acquired); King Doot, Rift Slug, Ancient Golem all acquired; current companion RIP Tide
# Doot = King Doot (babaMummy) is my read; PLAN 7.6 ignore list names companions, so this page feeds no card moves unless Zack changes that
# FLAGS for spec review (ladder not changed): GOAL says the save has no pet data, it does now; r1 has no count field in the parse (68 acquired counts every companion, not base pets), no driver; r2 and r3 passed (all three acquired)
stages:
  - {stage: "Early W6", label: "Every base pet owned (Zack 2026-11-28; Toolbox raw copy carries no companion data, tournament block has no team)", note: "Ladder r1, my read, done per Zack; no count field, no driver", source: "my_read", date: "2026-11-28"}
  - {stage: "Mid W6", label: "Doot owned (S, early-to-late power, falls off endgame)", note: "Ladder r2; Doot = King Doot is my read", source: "Griffy", date: "2026-07-19",
     drivers: [{name: "King Doot acquired", data: "account.companions.list[name=King_Doot].acquired", target: true}]}
  - {stage: "Late W6", label: "Rift Slug + Ancient Golem (A)", note: "Ladder r3", source: "Griffy", date: "2026-07-19",
     drivers: [{name: "Rift Slug acquired", data: "account.companions.list[name=Rift_Slug].acquired", target: true}, {name: "Ancient Golem acquired", data: "account.companions.list[name=Ancient_Golem].acquired", target: true}]}
```
<!-- STAGES:END -->
