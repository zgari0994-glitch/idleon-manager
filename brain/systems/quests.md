---
name: quests
description: Quests: state, how it works, links, plan, today
---
# Quests

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: misc/quests (guide L185)
- AutoReview: none (AutoReview does not rate it)
- Planner: NONE (nothing checks this yet)
- Creator rows: 696
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Finish quests that unlock permanent things (Chizoar keys, Death Wish)"
coverage: partial   # audit 2026-11-28: both rungs dated Griffy; owner gap stays
ladder:
  - {tier: 1, target: "Bellows quest 3 (giant Neyeptune kill) -> daily Chizoar keys", source: "Griffy", date: "2026-11-07"}
  - {tier: 2, target: "Secret-area quest: 777 Bone Meal -> Death Wish", source: "Griffy", date: "2026-10-28"}
objective: {rung: 1, now: null, target: 1, eta_days: null}
check: {cadence: weekly, who: "UNASSIGNED", look_at: "open quest steps; claim ghosts to inventory, not storage"}
buffs:
  - {source: "none, one line", world: 0, owned: null, now: null, next: null, owner: "UNASSIGNED"}
triggers:
  - {when: "Chizoar keys unlocked", then: "add daily key to the owner card"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Kill a giant Neyeptune for Bellows quest 3", stat: "Chizoar keys", gain_pct: null, unblocks: [], source: "Griffy", active_min: 10, wait_hr: null, cost: null, urgent: false}
# OWNER GAP; 76 quests listed, only 2 creator-backed rungs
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
# T264 queue 96 stages block. Stage tag per row = my read (no creator names quest stages); rows from the approved GOAL ladder above
# Save 20261220T2226: Bellows 3 done on all 11; Meel 2 (777 Bonemeal -> Death Wish) done on Cat, Ticles, Tastic, Tacular, not started (-1) on the other 7; Bonemeal owned 26.3M; 1 Death Wish in storage/bags
# FLAGS for spec review (ladder not changed): r1 passed (Bellows 3 on all 11), objective stale (rung 1, now null); r2 doesn't say how many characters need Death Wish (4 of 11 done)
stages:
  - {stage: "Late W6", label: "Bellows quest 3 (giant Neyeptune) for daily Chizoar keys", note: "Ladder r1", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Zemo Bellows 3", data: "characters[name=Autiszemo].questComplete.Bellows3", target: 1}, {name: "Topher Bellows 3", data: "characters[name=Autistopher].questComplete.Bellows3", target: 1}]}
  - {stage: "Late W6", label: "Meel quest 2: 777 Bonemeal for Death Wish", note: "Ladder r2", source: "Griffy", date: "2026-10-28",
     drivers: [{name: "Zemo Meel 2", data: "characters[name=Autiszemo].questComplete.Meel2", target: 1}, {name: "Bish Meel 2", data: "characters[name=Autistabish].questComplete.Meel2", target: 1}, {name: "Totle Meel 2", data: "characters[name=Autistotle].questComplete.Meel2", target: 1}, {name: "Matic Meel 2", data: "characters[name=Autistomatic].questComplete.Meel2", target: 1}, {name: "Naut Meel 2", data: "characters[name=Autistronaut].questComplete.Meel2", target: 1}, {name: "Topher Meel 2", data: "characters[name=Autistopher].questComplete.Meel2", target: 1}, {name: "Tachio Meel 2", data: "characters[name=Autistachio].questComplete.Meel2", target: 1}]}
```
<!-- STAGES:END -->
