---
name: owl
description: Owl: state, how it works, links, plan, today
---
# Owl

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: clickers/owl (guide L219)
- AutoReview: Owl
- Planner: model/owl.py
- Creator rows: 70
- Findings: none
- Checklist: [[owl]]: passive progress when checking in
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Feather reset to 28 restarts (MF21), upgrade Shiny Feathers after each reset (Griffy 2026-09-21)"
coverage: sourced
ladder:
  - {tier: 1, target: "Restarts 24 -> 28 (MF21), then 29-32 (MF22-25)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Shiny Feathers after each reset (all stat helps accuracy)", source: "Griffy", date: "2026-09-21"}
  - {tier: 3, target: "Feather/fish production week: vote it, push clicker that week", source: "Griffy", date: "2026-01-29"}
objective: {rung: 1, now: "Feather Restart 24", target: "28", eta_days: null}
check: {cadence: daily, who: "Autistopher", look_at: "restart count, feathers 1.01e32"}
buffs: []
triggers:
  - {when: "ballot has feather + fish production", then: "push Owl hard that week"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Feather reset, then buy Shiny Feathers + the 5 cheap upgrades (all under 7e27, have 1.01e32)", stat: "all stat", gain_pct: null, unblocks: [], source: "Griffy 2026-09-21 KHuU392EW-4 00:49:43", active_min: 3, wait_hr: null, cost: null, urgent: false}
# GAP: nextLvReq=0 in parser, so feathers needed per restart unknown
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
# T262 queue 96 stages block. Stage tag per row = my read (no creator names owl stages); rows from the approved GOAL ladder above
# Save 20261220T2226: Feather Restart 18, Great Mega Reset 21, 10/10 megafeathers, Shiny Feathers 160, feathers 1.86e31; this week's selected meritocracy option = Feather/Fish rate (index 12, selected, not active yet)
# FLAGS for spec review (ladder not changed): r1 "Restarts 24 -> 28" doesn't match the save (Feather_Restart reads 18; 21 is the Mega Reset count, "MF21" likely that); objective stale
stages:
  - {stage: "Early W7", label: "Feather restarts to 28, then 29-32", note: "Ladder r1", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Feather Restart", data: "account.owl.upgrades[name=Feather_Restart].level", target: 28}, {name: "Great Mega Reset", data: "account.owl.upgrades[name=The_Great_Mega_Reset].level"}]}
  - {stage: "Early W7", label: "Shiny Feathers after each reset", note: "Ladder r2", source: "Griffy", date: "2026-09-21",
     drivers: [{name: "Shiny Feathers", data: "account.owl.upgrades[name=Shiny_Feathers].level"}]}
  - {stage: "Mid W7", label: "Feather/fish week: vote it, push clicker", note: "Ladder r3", source: "Griffy", date: "2026-01-29",
     drivers: [{name: "Feather/Fish option selected", data: "account.voteBallot.meritocracyBonuses.12.selected"}]}
```
<!-- STAGES:END -->
