---
name: lab_bonuses
description: Lab Bonuses: state, how it works, links, plan, today
---
# Lab Bonuses

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: world-4/laboratory (guide L112)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/lab.py
- Creator rows: 623
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Every lab bonus that matters connected (7 that matter)"
coverage: partial
ladder:
  - {tier: 1, target: "Rush Viral Connection first: it gates the other bonuses", source: "Griffy yxgmoZQ59mY @01:01:31", date: "2026-10-16"}
  - {tier: 2, target: "Light Chemistry Set (vials x2), Gilded Tubing (3x refine), Animal Farm, Spiritual Growth (+50% W6 XP), Depot Studies PhD (1.3x crop depot), Banking Fury. Order inside T2 = my read", source: "Nocturne xbgzLX2lQWU @29:41 (2023-08-12), Ksw1ekzoEvI @06:34 (2022-05-30); Griffy @01:01:43 (2026-10-16); idleon.wiki; Banking Fury my_read", date: "2026-11-28"}
  - {tier: 3, target: "Viaduct stays off unless liquid cap is the limit (x5 cap, -30% regen). Sigils last", source: "Nocturne mV9FYO8jR10 @23:41 (2024-02-16); idleon.wiki; Griffy skipped Sigils (2026-10-16)", date: "2026-11-28"}
objective: {rung: 1, now: "9/18 on", target: null, eta_days: null}
check: {cadence: weekly, who: "Autistocat", look_at: "lab layout: which bonuses are lit"}
buffs:
  - {source: "line width/range: breeding +5% line width, Wild Boar, summoning range, jewels", world: 4, owned: null, now: null, next: null, owner: "lab owner"}
triggers:
  - {when: "a lab-wide jewel or more line width lands", then: "re-layout and re-check which bonuses light"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Confirm in game why each of the 9 is off (out of range vs not unlocked)", stat: "lab", gain_pct: null, unblocks: [], source: "my_read", active_min: 5, wait_hr: null, cost: null, urgent: false}
# GAP: no creator order inside T2; Banking Fury unsourced; the parser doesn't say off-because-range vs locked
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)
- Viral Connection first, it unlocks the rest (Griffy 2026-10-16). Viaduct off unless liquid cap binds (Nocturne 2024-02-16). Sigils last (Griffy skipped them).

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)
# gap: WAITING CREATOR: T2 order + Banking Fury (Batch 3 search).

<!-- STAGES:START -->
```yaml
# T262 queue 96 stages block. Stage tag per row = my read (no creator names lab stages); rows from the approved GOAL ladder above
# Save 20261220T2226: all 18 lab bonuses read active, Viaduct and Sigils included
# FLAGS for spec review (ladder not changed): r1 + r2 passed (all on); objective stale ("9/18 on"); r3 says Viaduct stays off unless liquid cap is the limit, but it reads on; "Light Chemistry Set" mapped to My_1st_Chemistry_Set (my read)
stages:
  - {stage: "Early W6", label: "Viral Connection first", note: "Ladder r1: gates the others", source: "Griffy", date: "2026-10-16",
     drivers: [{name: "Viral Connection", data: "account.lab.labBonuses[name=Viral_Connection].active", target: true}]}
  - {stage: "Late W6", label: "Chemistry Set, Gilded Tubing, Animal Farm, Spiritual Growth, Depot PhD, Banking Fury", note: "Ladder r2: order inside = my read", source: "Nocturne + Griffy + idleon.wiki", date: "2026-11-28",
     drivers: [{name: "Chemistry Set", data: "account.lab.labBonuses[name=My_1st_Chemistry_Set].active", target: true}, {name: "Gilded Tubing", data: "account.lab.labBonuses[name=Gilded_Cyclical_Tubing].active", target: true}, {name: "Animal Farm", data: "account.lab.labBonuses[name=Animal_Farm].active", target: true}, {name: "Spiritual Growth", data: "account.lab.labBonuses[name=Spiritual_Growth].active", target: true}, {name: "Depot Studies PhD", data: "account.lab.labBonuses[name=Depot_Studies_PhD].active", target: true}, {name: "Banking Fury", data: "account.lab.labBonuses[name=Unadulterated_Banking_Fury].active", target: true}]}
  - {stage: "Early W7", label: "Viaduct off unless liquid cap is the limit; Sigils last", note: "Ladder r3", source: "Nocturne + idleon.wiki + Griffy", date: "2026-11-28",
     drivers: [{name: "Viaduct", data: "account.lab.labBonuses[name=Viaduct_of_the_Gods].active"}, {name: "Sigils", data: "account.lab.labBonuses[name=Sigils_of_Olden_Alchemy].active"}]}
```
<!-- STAGES:END -->
