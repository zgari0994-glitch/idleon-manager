---
name: family_bonuses
description: Family Bonuses: state, how it works, links, plan, today
---
# Family Bonuses

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: GAP: no Toolbox page mapped
- AutoReview: none (AutoReview does not rate it)
- Planner: NONE (nothing checks this yet)
- Creator rows: 0
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 11 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # passive: highest level per class feeds all characters
goal: "Family bonuses rise as a side effect of leveling; no direct spend"
coverage: partial
ladder:
  - {tier: 1, target: "Keep every character leveling (talent points + family bonus)", source: "Griffy", date: "2026-10-04"}   # N5yJ4-tZLbY 00:01:00
  - {tier: 2, target: "Lowest family values: Shaman 1.36, Voidwalker 3.76, Beast Master 4.09, Bubonic Conjuror 4.09, Royal Guardian 4.96 (gain per level not known)", source: "Toolbox", date: "2026-11-28"}
objective: {rung: 1, now: "passive", target: null, eta_days: null}
check: {cadence: weekly, who: "UNASSIGNED", look_at: "characters[].familyBonuses"}
buffs: []
triggers:
  - {when: "a class swap or new class is planned", then: "check which family bonus it raises or drops"}
stall: {pulls_no_progress: 6, eta_over_days: 90}
tasks: []   # no direct action; Family Guy only buffs the character using it (Griffy 2026-10-04)
# gap: family bonus formula per class not in model, so no 'level X for +Y' ranking; Shaman/Beast Master/Bubonic have no roster character. Values mapped @<char>.familyBonuses (2026-11-28).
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
# T261 queue 96 stages block. Stage tag per row = my read (no creator names family bonus stages); rows from the approved GOAL ladder above
# Save 20261220T2226: family values Shaman 1.36, Wind Walker 1.76, Voidwalker 3.97, Bubonic Conjuror 4.22, Beast Master 4.24, Royal Guardian 5.47, Maestro 5.46, Arcane Cultist 6.40
# Family bonuses rise passively with level, so no targets
# FLAGS for spec review (ladder not changed): r2 lowest-values list stale (Voidwalker 3.76 -> 3.97, Beast Master 4.09 -> 4.24, Bubonic 4.09 -> 4.22, Royal Guardian 4.96 -> 5.47) and misses Wind Walker 1.76, now second lowest; owner still unassigned
stages:
  - {stage: "Early W6", label: "Keep every character leveling (talent points + family bonus)", note: "Ladder r1", source: "Griffy", date: "2026-10-04",
     drivers: [{name: "Shaman family value", data: "characters.0.familyBonuses.Shaman"}, {name: "Wind Walker family value", data: "characters.0.familyBonuses.Wind_Walker"}]}
  - {stage: "Mid W7", label: "Lowest family values: Shaman, Voidwalker, Beast Master, Bubonic Conjuror, Royal Guardian", note: "Ladder r2; gain per level not known", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Voidwalker family value", data: "characters.0.familyBonuses.Voidwalker"}, {name: "Beast Master family value", data: "characters.0.familyBonuses.Beast_Master"}, {name: "Bubonic Conjuror family value", data: "characters.0.familyBonuses.Bubonic_Conjuror"}, {name: "Royal Guardian family value", data: "characters.0.familyBonuses.Royal_Guardian"}]}
```
<!-- STAGES:END -->
