---
name: alchemy_p2w
description: Alchemy P2W: state, how it works, links, plan, today
---
# Alchemy P2W

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: world-2/cauldrons (guide L79)
- AutoReview: Pay2Win
- Planner: model/alchemy.py
- Creator rows: 204
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "All P2W maxed (Zack 2026-11-27); only the small buy when the highest alchemy level rises"
coverage: sourced
ladder:
  - {tier: 1, target: "All cauldron, liquid and vial P2W maxed", source: "Zack", date: "2026-11-27", done: true}   # DONE
  - {tier: 2, target: "Buy the new P2W level each time the highest character's alchemy level sets a new high (minor)", source: "Zack", date: "2026-11-27"}
objective: {rung: 2, now: "maxed", target: "next alchemy-level unlock", eta_days: null}
check: {cadence: weekly, who: "Autistocat", look_at: "highest alchemy level vs last P2W unlock"}
buffs: []
triggers:
  - {when: "highest alchemy level rises", then: "buy the new P2W level (minor, low score)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Buy a 90% Bargain Tag + Dense Water daily, spend most liquid each day", stat: "alchemy", gain_pct: null, unblocks: ["alchemy_bubbles"], source: "Griffy 2026-11-07 __0_dvPFI_E 24:41", active_min: 1, wait_hr: null, cost: null, urgent: false}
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
# T252 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: every cauldron and liquid P2W row costToMax 0; player P2W speed + extra EXP at level 178 = Cat's alchemy 178 (highest)
# No flags: r1 done as marked, r2 is the standing small buy (P2W player level matches the highest alchemy level now)
stages:
  - {stage: "Late W6", label: "All P2W maxed", note: "Ladder r1 (done): cauldron, liquid and vial P2W", source: "Zack", date: "2026-11-27",
     drivers: [{name: "Power cauldron speed cost to max", data: "account.alchemy.p2w.cauldrons.0.speed.costToMax", target: 0}, {name: "Water liquid regen cost to max", data: "account.alchemy.p2w.liquids.0.regen.costToMax", target: 0}]}
  - {stage: "True Max", label: "New P2W level when alchemy rises", note: "Ladder r2: buy the new player P2W level each time the highest alchemy level sets a new high (minor)", source: "Zack", date: "2026-11-27",
     drivers: [{name: "P2W player speed level", data: "account.alchemy.p2w.player.speedLv"}, {name: "P2W player extra EXP level", data: "account.alchemy.p2w.player.extraExpLv"}, {name: "Cat alchemy level (highest)", data: "characters.1.skillsInfo.alchemy.level"}]}
  - {stage: "Late W7", label: "Daily Bargain Tag + Dense Water, spend liquid", note: "GOAL task: 90% Bargain Tag and Dense Water daily, spend most liquid each day while Cranium Cooking is weak (Griffy 00:26:29)", source: "Griffy 2026-11-07 __0_dvPFI_E 00:24:41", date: "2026-11-07",
     drivers: [{name: "Water drops held", data: "account.alchemy.liquids.0"}, {name: "Liquid N2 held", data: "account.alchemy.liquids.1"}]}
```
<!-- STAGES:END -->
