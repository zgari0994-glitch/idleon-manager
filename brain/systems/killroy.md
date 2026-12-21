---
name: killroy
description: Killroy: state, how it works, links, plan, today
---
# Killroy

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistacular, Autistastic, Autistocat
- Toolbox: world-2/killroy (guide L84)
- AutoReview: Killroy
- Planner: model/killroy.py
- Creator rows: 167
- Findings: none
- Checklist: [[killroy]]: most effective point spend (Griffy/Pulse), skulls vs time, which class/character pushes rounds best (AC clouds?), how to get more rounds. He enjoys dice; show the real trade-off
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Killroy skull ratio 21.7% -> 66.7% and permanent upgrades bought in the sourced order"
coverage: partial   # audit 2026-11-28: r1 Griffy warrior-first run, r3 Griffy masterclass drops; r2 my_read
ladder:
  - {tier: 1, target: "Skulls upgrade 5 -> 16 (AutoReview target ratio)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Dungeon Credits and Pearls: exactly 1 level each once available", source: "AutoReview", date: "2026-11-28"}
  - {tier: 3, target: "Permanent: Artifact Find 5 -> more (sailing), Masterclass Drops 10 -> more, then Jade/W7 EXP/Crop Evo", source: "AutoReview", date: "2026-11-28"}
objective: {rung: 1, now: 5, target: 16, eta_days: null}
check: {cadence: weekly, who: "class of the week: Autistastic (warrior), Autistacular (archer), Autistocat (mage)", split: "class of the week, locked by Zack 2026-11-28", look_at: "skulls balance, permanent upgrade next costs"}
buffs:
  - {source: "Arcane Cultist best for Killroy: poisons + ghosts + screen coverage (Griffy 2026-08-03)", world: 2, owned: true, now: null, next: null, owner: "Autistocat"}
triggers:
  - {when: "3rd weekly fight unlocked (1%/lvl perm)", then: "add a 3rd fight to the weekly"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Weekly Killroy fights on Cat first; spend skulls on Skulls upgrade toward 16", stat: "skull ratio", gain_pct: null, unblocks: ["sailing"], source: "AutoReview + Griffy", active_min: 5, wait_hr: null, cost: null, urgent: false}
# GAP: no creator spend order for the permanent upgrades (AutoReview "Respawn: idk exacts yet"); weekly class rotates mage/warrior/archer: strongest fighter of that class gets the weekly check; AC is the mage (Zack 2026-11-27)
# audit 2026-11-28: r1 Skulls upgrade: Griffy 2025-11-02 Sn28VbELcLw 00:13:15 (first runs on the warrior for the upgrade). Target 16 = AutoReview ratio.
# audit 2026-11-28: r2 Dungeon Credits + Pearls 1 level each: no creator claim on those two; older Griffy (2022-09-17 iSC9tnCfe5g 00:04:35) pearls note is the W2 skull shop, not this. My read.
# audit 2026-11-28: r3 Masterclass Drops over more candy: Griffy 2026-07-29 _maMoJLg6YE 01:50:18; bonuses list Griffy 2026-04-23 kD7KZ5zX6Ss 00:16:17 (crop evo, artifact chance, masterclass).
# GAP: no creator claim on Killroy Dungeon Credits / Pearls upgrade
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

## History and lessons (moved from Project memory 2026-11-21; dated state is history, live data wins)
- 11-16: strongest fighter of each of the 3 class lines; schedule from Toolbox, show from weekly reset until confirmed. 11-21: wants the sourced best point spend; enjoys dice for the instant gain.

<!-- STAGES:START -->
```yaml
# T262 queue 96 stages block. Stage tag per row = my read (no creator names Killroy stages); rows from the approved GOAL ladder above
# Save 20261220T2226: +1% Bonus Skulls 7, Dungeon Drops 0, Pearl Drops 0, perm Artifact Find 5, perm Masterclass Drops 10, skulls 0, damage multi 1.52
# FLAGS for spec review (ladder not changed): objective stale (5, now 7); "Skulls upgrade" mapped to the "+1% Bonus Skulls" upgrade (my read); upgrades list has an unnamed 4th entry at 0
stages:
  - {stage: "Late W6", label: "Skulls upgrade to 16", note: "Ladder r1: AutoReview target ratio", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Bonus Skulls level", data: "account.killroy.upgrades[upgrade=+1% Bonus Skulls].level", target: 16}, {name: "Skulls", data: "account.killroy.skulls"}]}
  - {stage: "Early W7", label: "Dungeon Credits + Pearls 1 level each", note: "Ladder r2", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Dungeon Drops level", data: "account.killroy.upgrades[upgrade=Dungeon Drops].level", target: 1}, {name: "Pearl Drops level", data: "account.killroy.upgrades[upgrade=Pearl Drops].level", target: 1}]}
  - {stage: "Mid W7", label: "Permanent: Artifact Find, Masterclass Drops, then Jade/W7 EXP/Crop Evo", note: "Ladder r3", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Perm Artifact Find", data: "account.killroy.permanentUpgrades.1.level"}, {name: "Perm Masterclass Drops", data: "account.killroy.permanentUpgrades.6.level"}, {name: "Perm W7 EXP", data: "account.killroy.permanentUpgrades.7.level"}]}
```
<!-- STAGES:END -->
