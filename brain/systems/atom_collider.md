---
name: atom_collider
description: Atom Collider: state, how it works, links, plan, today
---
# Atom Collider

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-3/atom-collider (guide L94)
- AutoReview: Atom Collider
- Planner: model/atom.py
- Creator rows: 110
- Findings: none
- Checklist: [[atom_collider]]: never mentioned. Points, tweaks, creator rule
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Spend particles every day; Boron first (Griffy 2026-04-23), then cheapest useful atoms"
coverage: sourced
ladder:
  - {tier: 1, target: "Boron 40 -> 50 (alchemy upgrading)", source: "Griffy", date: "2026-04-23"}
  - {tier: 2, target: "Aluminium Stamp Supercharger 0 -> 50 (printer output feeds it)", source: "Griffy", date: "2026-01-29"}
  - {tier: 3, target: "AutoReview targets: Neon 32->50, Carbon 30->50, Fluoride 30->50, Oxygen 28->50, Magnesium 10->50", source: "AutoReview", date: "2026-11-28"}
now_path: "atoms.atoms[name~Boron].level|first"
objective: {rung: 1, now: "Boron 40/50 (next 410M), particles 61.9M", target: "Boron 50", eta_days: null}
check: {cadence: daily, who: "Autistastic", look_at: "particles vs cheapest atom; Boron cost"}
buffs:
  - {source: "Atom Collider building (Construction 130 -> 200)", world: 3, owned: true, now: 130, next: 200, owner: "Autistastic"}
triggers:
  - {when: "particles > cheapest open atom", then: "spend"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Boron is 410M, out of reach. Spend 51.5M of the 61.9M now: one level each of Aluminium, Lithium, Nitrogen, Hydrogen, Beryllium, Carbon, Oxygen, Sodium, Magnesium (all AutoReview targets), then save for Boron", stat: "particles", gain_pct: null, unblocks: [], source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:19:52", active_min: 5, wait_hr: null, cost: "61.9M particles", urgent: true}
# Filled 2026-11-28: Boron 410M, Helium 468M, Neon 44.8M. 61.9M is the parser value; confirm in game before spending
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
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above, then guidance claims
# Save 20261220T1548: 17.3B particles; atom max level 64 now (base 20 + superbit 10 + compass 14 + event shop 20), ladder targets say 50; 15 of 17 open, Sulfur + Chlorine locked; Boron next level 2.17B
# FLAGS for spec review (ladder not changed): r3 Neon passed (56 vs 50); r1-r3 "now" numbers stale (Boron 45, Carbon 45, Fluoride 40, Oxygen 43, Aluminium 9)
stages:
  - {stage: "Early W7", label: "Boron 50", note: "Ladder r1: Boron first, it makes alchemy upgrading easier; spend daily buys, level Boron, repeat", source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:19:52", date: "2026-04-23",
     drivers: [{name: "Boron level", data: "account.atoms.atoms.4.level", target: 50}]}
  - {stage: "Mid W7", label: "AutoReview atoms to 50", note: "Ladder r3: Neon, Carbon, Fluoride, Oxygen, Magnesium to 50", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Carbon level", data: "account.atoms.atoms.5.level", target: 50}, {name: "Fluoride level", data: "account.atoms.atoms.8.level", target: 50}, {name: "Oxygen level", data: "account.atoms.atoms.7.level", target: 50}, {name: "Magnesium level", data: "account.atoms.atoms.11.level", target: 50}, {name: "Neon level", data: "account.atoms.atoms.9.level", target: 50}]}
  - {stage: "Mid W7", label: "Aluminium Stamp Supercharger 50", note: "Ladder r2: printer output feeds it; Pulse 2026-09-15 r43UqKC2axI 00:11:22: supercharger can be maxed now and feeds tome", source: "Griffy", date: "2026-01-29",
     drivers: [{name: "Aluminium level", data: "account.atoms.atoms.12.level", target: 50}]}
  - {stage: "Late W7", label: "Unlock Sulfur, push it to the 40s", note: "New atom unlocks from a Jelly Operator obstruction bonus (Pulse 2026-09-18 1r5m4CvmZ-0 00:02:33); bottom W3 blood cell atom is easy to push to the 40s-50s", source: "Pulse 2026-09-22 s5M5dcdwXc4 00:07:42", date: "2026-09-22",
     drivers: [{name: "Sulfur locked", data: "account.atoms.atoms.15.locked", target: false}, {name: "Sulfur level", data: "account.atoms.atoms.15.level", target: 40}]}
  - {stage: "Late W7", label: "Unlock Chlorine (Lumi)", note: "New atom is very expensive but a big additive Lumi gain, worth it early", source: "Pulse 2026-10-19 DiimMepKdIs 00:27:44", date: "2026-10-19",
     drivers: [{name: "Chlorine locked", data: "account.atoms.atoms.16.locked", target: false}, {name: "Chlorine level", data: "account.atoms.atoms.16.level"}]}
```
<!-- STAGES:END -->
