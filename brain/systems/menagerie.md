---
name: menagerie
description: Menagerie: state, how it works, links, plan, today
---
# Menagerie

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/menagerie (guide L174)
- AutoReview: Luminous Menagerie
- Planner: model/menagerie.py
- Creator rows: 290
- Findings: none
- Open gaps: 17: How to get Shells (3 for rank 4) | 18: Pink Jellyfish unlock: what it takes | 19: Path to Sneaking Mastery 2 (Menagerie mission) | 39: Breezy Battle (10) + Citric Conflict (28): one-time proper push plan; worship 500+ needed for Equinox + Menagerie
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Rank up the Menagerie (rank 6) to open its gates: plate cap +10, Breeding Crucible, Shiny OverLVs, Night Marina odds, Cooking T13"
coverage: partial   # audit 2026-11-28: r1-r2 Pulse 2026-11-12 6sAjlzBW2sk; r3 already Pulse
ladder:
  - {tier: 1, target: "Rank 6 -> 7 (needs 3 shells, have 0)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "Mission 6: Worship best waves 961 -> 1100", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Buy next Black Star (owned 2)", source: "Pulse", date: "2026-11-16"}
now_path: "menagerie.shells"
objective: {rung: 1, now: 0, target: 3, eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "lumi (6.49K, +241), shells, missions"}
buffs:
  - {source: "Black Stars (doubler)", world: 7, owned: true, now: 2, next: 3, owner: "Autisticles"}
triggers:
  - {when: "shell gained", then: "check rank-up"}
  - {when: "Black Star affordable", then: "buy it (Pulse: strongest, scales hard, 1-2 more)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy cheapest boost (#4, Lv 6, 1.25K lumi) with the 6.49K on hand", stat: "boost", gain_pct: null, unblocks: [], source: "my_read", active_min: 1, wait_hr: null, cost: 1250, urgent: false}
  - {kind: unlock, do: "Push Worship waves 961 -> 1100 for Mission 6", stat: "mission", gain_pct: null, unblocks: ["shells"], source: "Toolbox", active_min: 20, wait_hr: null, cost: null, urgent: false}
# feeds Cooking speed (account priority) via Cooking T13. Mission 6 depends on Worship (Bish drives it, Tacular runs totem waves).
# audit 2026-11-28: r1 Rank 6 -> 7 shells: Pulse 2026-11-12 6sAjlzBW2sk 00:15:52 (Pink Jellyfish gives 7 shells, push coins).
# audit 2026-11-28: r2 Worship best waves 1100: Pulse 2026-11-12 6sAjlzBW2sk 00:17:56 (good time for TD best waves now given low roast buff). 1100 target = game data.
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
# Save 20261220T1548: Menagerie rank 9, shells 0 of 4 needed for the next rank; Best Waves mission 1,211 of 1,300 (claims 4); Black Stars 3 owned, 1 left; lumi 40.5K at 648/hr
# r1: Pink Jellyfish gives 7 shells, push coins (Pulse 2026-11-12); r2: good time for TD best waves now (Pulse 2026-11-12), 1100 = game data; r3: Black Star strongest, scales hard, 1-2 more (Pulse)
# FLAGS for spec review (ladder not changed): r1 passed (rank 9 vs 7); r2 passed (best waves 1,211 vs 1,100; mission now asks 1,300); r3 passed (3 Black Stars vs owned 2); objective stale (rank 6 -> 7, 3 shells)
stages:
  - {stage: "Early W7", label: "Rank 6 -> 7 (needs 3 shells)", note: "Ladder r1", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Menagerie rank", data: "account.menagerie.rank", target: 7}, {name: "Shells", data: "account.menagerie.shells"}, {name: "Shells needed for next rank", data: "account.menagerie.shellReq"}]}
  - {stage: "Mid W7", label: "Mission 6: Worship best waves 961 -> 1100", note: "Ladder r2; Bish drives Worship, Tacular runs totem waves", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Best Waves mission progress", data: "account.menagerie.missions.5.progress", target: 1100}, {name: "Best Waves mission requirement", data: "account.menagerie.missions.5.requirement"}]}
  - {stage: "Late W7", label: "Buy next Black Star", note: "Ladder r3 (owned 2 then)", source: "Pulse", date: "2026-11-16",
     drivers: [{name: "Black Stars owned", data: "account.menagerie.doublers.blackStars.owned", target: 3}, {name: "Black Stars left", data: "account.menagerie.doublers.blackStars.left"}, {name: "Lumi", data: "account.menagerie.lumi"}]}
```
<!-- STAGES:END -->
