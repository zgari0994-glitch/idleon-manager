---
name: equinox
description: Equinox: state, how it works, links, plan, today
---
# Equinox

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: world-3/equinox (guide L95)
- AutoReview: Equinox
- Planner: model/equinox.py
- Creator rows: 130
- Findings: none
- Open gaps: 39: Breezy Battle (10) + Citric Conflict (28): one-time proper push plan; worship 500+ needed for Equinox + Menagerie
- Checklist: [[equinox]] needs X ladles at once; ladle spend must check this (was told to spend them on 11-20)
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Dreams 21 -> 76 and Equinox upgrades to their caps; ladles held for Equinox needs"
coverage: partial   # audit 2026-11-28: r1-r3 Griffy 2026-03-10 UGgnjvIRdms; exact levels = AutoReview
ladder:
  - {tier: 1, target: "Recommended upgrades: Equinox Symbols, Voter Rights, Nonstop Studies", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Laboratory Fuse 0 -> 10, Metal Detector 0 -> 20, Slow Roast Wiz 6 -> 19 cap, Matching Scims 20 -> 27 cap", source: "AutoReview", date: "2026-11-28"}
  - {tier: 3, target: "Dreams 22, 27, 29, 32, 33, 35 (raise upgrade caps); Nightmares need Research: Equinox Nightmares", source: "AutoReview", date: "2026-11-28"}
now_path: "equinox.completedClouds"
objective: {rung: 1, now: "21/76 dreams, bar 4.06K/5.49K at 822/hr", target: null, eta_days: null}
check: {cadence: daily, who: "Autistopher", look_at: "bar full? which dream is next"}
buffs:
  - {source: "Leek Spirit x3.5 fill rate (Griffy 2026-07-19); Liquidvestment 11/11 (S tier, Griffy)", world: 3, owned: null, now: "822/hr", next: null, owner: "Autistopher"}
triggers:
  - {when: "bar full", then: "spend on the next recommended upgrade"}
  - {when: "Bob Joe Pickle count hits 100", then: "do the Equinox unlock (Zack 2026-11-21)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Work the next dream (29 / 32 per AutoReview) and buy Laboratory Fuse when the bar fills", stat: "equinox", gain_pct: null, unblocks: ["lab_bonuses"], source: "AutoReview", active_min: 5, wait_hr: 2, cost: null, urgent: false}
# GAP 39 open (Breezy Battle 10 + Citric Conflict 28 push plan, worship 500+); ladle count needed at once not in parser
# audit 2026-11-28: r1 Equinox Symbols: Griffy 2026-04-23 kD7KZ5zX6Ss 00:22:27 (bonus talent levels like Rift Slug). Voter Rights / Nonstop Studies: no claim, AutoReview pick.
# audit 2026-11-28: r2 Slow Roast Wiz + Liquidvestment priority: Griffy 2026-03-10 UGgnjvIRdms 00:32:46. Lab Fuse / Metal Detector / Matching Scims levels = AutoReview.
# audit 2026-11-28: r3 Dreams raise caps: Griffy 2026-03-10 UGgnjvIRdms 00:30:12 + 00:33:16 (upgrade Dreams periodically).
# GAP: no creator claim on Voter Rights, Nonstop Studies, Lab Fuse, Metal Detector, Matching Scims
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
# T250 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: 31 dreams done (ladder objective said 21), 5 active. Symbols 0/24, Voter Rights 0/30, Nonstop Studies locked, Lab Fuse 0/10, Metal Detector 0/21, Slow Roast Wiz 11/26, Matching Scims 37/38
# Dream N = challenges index N-1 (dream 22 = Bobjoepickle vial, +5 Faux Jewels cap). Done = not locked and not active
# FLAGS for spec review (ladder not changed): r2 Matching Scims 27 passed (37), Slow Roast cap is 26 not 19; r3 dreams 27, 29, 32, 33 already done; Griffy 2026-04-23 kD7KZ5zX6Ss 00:22:27 says do not prioritize Lab Fuse (r2 lists it)
stages:
  - {stage: "Mid W7", label: "Symbols, Voter Rights, Nonstop Studies", note: "Ladder r1; voters and non-stop first if not maxed, then Symbols. Targets = save caps", source: "Pulse 2026-09-04 ofuB4YV8gkM 00:18:06", date: "2026-09-04",
     drivers: [{name: "Equinox Symbols level", data: "account.equinox.upgrades.10.lvl", target: 24}, {name: "Voter Rights level", data: "account.equinox.upgrades.11.lvl", target: 30}, {name: "Nonstop Studies unlocked", data: "account.equinox.upgrades.12.unlocked", target: true}]}
  - {stage: "Mid W7", label: "Lab Fuse, Metal Detector, Slow Roast, Scims", note: "Ladder r2 levels (AutoReview); Slow Roast Wiz is a main reason for Equinox", source: "Griffy 2026-03-10 UGgnjvIRdms 00:32:46", date: "2026-03-10",
     drivers: [{name: "Laboratory Fuse level", data: "account.equinox.upgrades.6.lvl", target: 10}, {name: "Metal Detector level", data: "account.equinox.upgrades.7.lvl", target: 20}, {name: "Slow Roast Wiz level", data: "account.equinox.upgrades.5.lvl", target: 19}, {name: "Matching Scims level", data: "account.equinox.upgrades.4.lvl", target: 27}]}
  - {stage: "Late W7", label: "Cap-raising dreams, then all 76", note: "Ladder r3: dreams 22 and 35 still open (27, 29, 32, 33 done); Nightmares need Research: Equinox Nightmares (no driver)", source: "Griffy 2026-03-10 UGgnjvIRdms 00:30:12", date: "2026-03-10",
     drivers: [{name: "Dream 22 (Bobjoepickle vial Lv 2)", data: "account.equinox.challenges.21.current", target: 2}, {name: "Dream 35 (all sneaking hats)", data: "account.equinox.challenges.34.current", target: 15}, {name: "Dreams done", data: "account.equinox.completedClouds", target: 76}]}
```
<!-- STAGES:END -->
