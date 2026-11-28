---
name: worship
description: Worship: state, how it works, links, plan, today
---
# Worship

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistabish
- Toolbox: world-3/worship (guide L98)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/worship.py
- Creator rows: 767
- Findings: none
- Open gaps: 39: Breezy Battle (10) + Citric Conflict (28): one-time proper push plan; worship 500+ needed for Equinox + Menagerie
- Checklist: [[worship]]: green souls, one day of everyone's worship power to hit 1B and max (verify), when
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder            # Worship 500+ gates Equinox + Menagerie (gap 39)
goal: "Totem waves high enough to unlock every TD prayer and reach Worship 500+ for Equinox and Menagerie"
coverage: partial
ladder:
  - {tier: 1, target: "Breezy Battle wave 14 (souls start dropping there), Nocturne Breezy setup", source: "Griffy 2026-10-28 (wave 14 souls); Nocturne n4FfhencDKc (2025-09-08) setup", date: "2026-10-28"}
  - {tier: 2, target: "Citric Conflict: push as far as the setup allows (more waves = more souls); wave 28 finish line = my read", source: "Nocturne 1yxTlQCYrug (2025-06-16) setup; Nocturne Zf-w8n2wt-w @00:22:34 (2023-09-05); 28 my_read", date: "2026-11-28"}
  - {tier: 3, target: "Goblin Gorefest wave 10 (Big Brain Time), 25 (Skilled Dimwit), 81 (Shiny Snitch)", source: "Griffy (81); fan gameslikefinder (10/25), verify in game", date: "2026-11-07"}
  - {tier: 4, target: "Worship 500+ on the characters Equinox/Menagerie need", source: "my_read", date: "2026-11-27"}
objective: {rung: 1, now: null, target: 14, eta_days: null}   # wave numbers not in the lookup output, need totems drill-in
check: {cadence: daily, who: "every_character", look_at: "Worship level + charge on each card; owner does the totem push"}
buffs:
  - {source: "Poisonic Elder to 5, Boulder Rollers to 10 (TD defense)", world: 3, owned: null, now: null, next: null, owner: "UNASSIGNED"}
triggers:
  - {when: "a totem rung wave reached", then: "route new prayer unlock to prayers owner (model/worship.py -> Autistacular)"}
  - {when: "wave 14 reached on a totem", then: "souls obtainable there (Griffy 2026-10-28): add to soul cover on Bish"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "One proper push on Breezy Battle to wave 14 (Nocturne setup)", stat: "souls", gain_pct: null, unblocks: [prayers, equinox, menagerie], source: "Griffy 2026-10-28 + Nocturne 2025-09-08", active_min: 15, wait_hr: null, cost: null, urgent: false}
# GAP: T2 wave 28 my read; T4 Worship req for Equinox/Menagerie unread; GG wave 10/25 prayer unlocks fan-only
# OWNER GAP: unassigned in jobs.yaml; needs Zack's pick
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)
- Higher cleared wave = more souls per pull (Nocturne 2023-09-05). Never forfeit the last wave: let the mobs kill the totem or you can lose progress (Nocturne TD guides 2025).

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)
# gap: WAITING CREATOR: T2 wave 28 = my read; Citric target (Batch 3 search).
