---
name: armor_sets
description: Armor Sets: state, how it works, links, plan, today
---
# Armor Sets

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-3/armor-smithy (guide L103)
- AutoReview: Armor Sets
- Planner: model/armor.py
- Creator rows: 0
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder            # set bonuses: Prehistoric = W7 skill EXP, Emperor = ribbons/exalted stamps multi
goal: "Every armor set completed for its bonus even when not worn (Griffy 2026-10-28)"
coverage: partial   # audit 2026-11-28: r2-r4 supported by Griffy armor order + Pulse RG gear; set picks inside = my_read
ladder:
  - {tier: 1, target: "Lustre set bonus obtained (75%) even though Lustre isn't worn", source: "Griffy", date: "2026-11-07"}
  - {tier: 2, target: "Prehistoric Set (W7 skill EXP)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Emperor Set (ribbons + exalted stamps multi)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 4, target: "Secret Set (gold food), Godshard Set (summoning winners); 19/19 sets", source: "Toolbox", date: "2026-11-27"}
now_path: "armorSmithy.unlockedSets|len"
objective: {rung: 1, now: "15/19 sets unlocked", target: 19, eta_days: null}
check: {cadence: weekly, who: "Autistastic", look_at: "missing parts per set (model/armor.py)"}
buffs:
  - {source: "W6 upgrade stones, buy immediately (Griffy 2026-05-03)", world: 6, owned: null, now: null, next: null, owner: "Autistotle"}
triggers:
  - {when: "a set completes", then: "next set by bonus vs main goal (Prehistoric first if W7 skills on POW chain)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Craft/farm the cheapest missing part of the lowest open rung", stat: "set bonus", gain_pct: null, unblocks: [], source: "Griffy", active_min: 10, wait_hr: null, cost: null, urgent: false}
# Zack rollout item "anvil + armor": anvil block still missing (nothing bucket)
# audit 2026-11-28: r2 Prehistoric + r3 Emperor: Griffy 2026-10-28 C2oiRVIpmq8 01:04:18 (tentative armor order Troll > Magma > Kruk > Marble > Godshard > Emperor > Prehistoric, asks for correction); Pulse 2026-10-16 R2Tm1pY_1Ls 00:05:05 (full Emperor + Prehistoric on Royal Guardian).
# audit 2026-11-28: r4 Secret + Godshard sets, 19/19: Griffy 2026-11-07 __0_dvPFI_E 00:09:39 wants set bonuses running asap. Secret/Godshard specifics = my read.
# GAP: no creator claim on Secret Set or Godshard Set priority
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
- 11-14 (superseded goal): Breezy Souls for Tatters of the Gods + Crystal Skull to finish one Godshard set; Autistotle wears it to claim, armor back to Autistastic. Also wants to know each character's golden food/gear and whether upgrading matters now (old doc Gear-and-Food.md).

<!-- STAGES:START -->
```yaml
# T250 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview has Armor Sets at Mid W7 tier 5, next tier Late W7); rows from the approved GOAL ladder above
# Save 20261220T1548: 18 of 19 sets unlocked (ladder objective said 15 on 11-27). Only Prehistoric Set (2x W7 skill EXP) is missing
# Ladder r1 (Lustre), r3 (Emperor) and r4 (Secret + Godshard) already passed: flagged for spec review, ladder not changed. Set bonus counts when unlocked, worn or not
stages:
  - {stage: "Early W7", label: "Lustre set bonus", note: "Get the Lustre set bonus (+75% total damage) even if Lustre isn't worn (ladder r1, done)", source: "Griffy 2026-11-07", date: "2026-11-07",
     drivers: [{name: "Lustre Set unlocked", data: "account.armorSmithy.sets.9.unlocked", target: true}]}
  - {stage: "Mid W7", label: "Prehistoric Set", note: "Prehistoric Set: 2x EXP in all W7 skills, needs 6 tools + 1 weapon of the set (ladder r2). Griffy's order puts it after Emperor", source: "Griffy 2026-10-28 C2oiRVIpmq8 01:04:18", date: "2026-10-28",
     drivers: [{name: "Prehistoric Set unlocked", data: "account.armorSmithy.sets.18.unlocked", target: true}]}
  - {stage: "Mid W7", label: "Emperor Set", note: "Emperor Set: ribbons and exalted stamps give 1.20x more (ladder r3, done)", source: "Pulse 2026-10-16 R2Tm1pY_1Ls 00:05:05", date: "2026-10-16",
     drivers: [{name: "Emperor Set unlocked", data: "account.armorSmithy.sets.17.unlocked", target: true}]}
  - {stage: "Late W7", label: "All 19 sets", note: "Secret Set (1.25x gold food) and Godshard Set (summoning winners) to finish 19/19; set bonuses running asap (ladder r4, both done; Secret/Godshard priority my read)", source: "Griffy 2026-11-07 __0_dvPFI_E 00:09:39", date: "2026-11-07",
     drivers: [{name: "Secret Set unlocked", data: "account.armorSmithy.sets.12.unlocked", target: true}, {name: "Godshard Set unlocked", data: "account.armorSmithy.sets.16.unlocked", target: true}]}
```
<!-- STAGES:END -->
