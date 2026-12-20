---
name: friend_bonuses
description: Friend Bonuses: state, how it works, links, plan, today
---
# Friend Bonuses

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
role: independent
goal: "Fill the empty friend bonuses: Total Damage + Skill Efficiency are 0 (Griffy: get them for damage and efficiency)"
coverage: sourced
ladder:
  - {tier: 1, target: "3 slots in use, all IdleOnLech: Class EXP 13.5%, Drop Rate 11.2%, Coins 23.3%. Damage, Skill Eff, Skill EXP, Extra Kills = 0", source: "Toolbox", date: "2026-11-28"}
  - {tier: 2, target: "Pick which 3 bonuses the slots hold; Griffy values damage + skill efficiency", source: "Griffy", date: "2026-09-27"}   # GgGwaPlW90M 00:15:30
  - {tier: 3, target: "More slots: Spearfish +1; Piggy doubles bonuses + 2 slots; Slot of Friendship (200) = D tier", source: "Griffy", date: "2026-07-19"}   # 8C9vFwK6bUg 00:17:18 / 00:24:03; Pulse 2026-10-21 D tier
now_path: "friendBonusStats.slots"
objective: {rung: 1, now: 3, target: null, eta_days: null}   # bonuses filled
check: {cadence: monthly, who: "Zack", look_at: "friendBonusStats"}
buffs: []
triggers: []
stall: {pulls_no_progress: 6, eta_over_days: 90}
tasks:
  - {kind: routine, do: "Decide slot picks (keep Drop Rate/Class EXP/Coins vs swap one to Total Damage or Skill Eff)", stat: "dmg / eff", gain_pct: null, unblocks: [], source: "Griffy", active_min: 5, wait_hr: null, cost: null, urgent: false}
# gap: none (Closed 2026-11-28: multiplier 1 = Piggy not doubling, 3 slots, 3 IdleOnLech bonuses read. In-game: Spearfish owned?)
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
# T261 queue 96 stages block. Stage tag per row = my read (no creator names friend bonus stages); rows from the approved GOAL ladder above
# Save 20261220T2226: 6 slots, multiplier 2 (doubling on); 5 bonuses filled, all IdleOnLech: Total Damage 116.6%, Class EXP 27.0%, Drop Rate 22.5%, Skill EXP 35.0%, Coins 46.6%; Skill Efficiency 0, Extra Kills 0
# FLAGS for spec review (ladder not changed): r1 stale (3 slots and Damage 0 then; now 6 slots, Damage filled, values doubled); r3 looks passed (6 slots and multiplier 2, so Piggy doubling is on, my read), Slot of Friendship not readable; Skill Efficiency (Griffy's other pick) still 0 with 5 of 6 slots used
stages:
  - {stage: "Early W6", label: "Fill the slots: Total Damage + Skill Efficiency first", note: "Ladder r1 (counts stale)", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Friend bonus slots", data: "account.friendBonusStats.slots"}, {name: "Total Damage friend bonus", data: "account.friendBonusStats.bonuses[statIndex=0].value"}]}
  - {stage: "Mid W6", label: "Pick which bonuses the slots hold; Griffy values damage + skill efficiency", note: "Ladder r2", source: "Griffy", date: "2026-09-27",
     drivers: [{name: "Skill Efficiency friend bonus", data: "account.friendBonusStats.bonuses[statIndex=2].value"}, {name: "Extra Kills friend bonus", data: "account.friendBonusStats.bonuses[statIndex=6].value"}]}
  - {stage: "Late W6", label: "More slots: Spearfish +1; Piggy doubles bonuses + 2 slots; Slot of Friendship (200) = D tier", note: "Ladder r3", source: "Griffy", date: "2026-07-19",
     drivers: [{name: "Friend bonus multiplier", data: "account.friendBonusStats.multiplier", target: 2}, {name: "Friend bonus slots", data: "account.friendBonusStats.slots"}]}
```
<!-- STAGES:END -->
