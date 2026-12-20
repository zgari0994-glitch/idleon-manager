---
name: dungeons
description: Dungeons: state, how it works, links, plan, today
---
# Dungeons

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: unassigned in jobs.yaml
- Toolbox: misc/dungeons (guide L204)
- AutoReview: none (AutoReview does not rate it)
- Planner: NONE (nothing checks this yet)
- Creator rows: 1104
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT synthesis 2026-11-28 batch 2 (claims DB, save 20261128T0256): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Rank 44 -> 45, flurbos into weapon power + class XP/accuracy, roll a 10-12% keychain, daily world boss in a full party"
coverage: sourced       # RNG item tier list is 2022 (old)
ladder:
  - {tier: 1, target: "Dungeon rank 44 -> 45: 451K of 490K progress (39K left)", source: "Toolbox", date: "2026-11-28"}
  - {tier: 2, target: "flurbos (14.9K) into weapon power and class XP / accuracy, not Mega Crit gambling", source: "Griffy", date: "2026-10-04"}
  - {tier: 3, target: "-7 keychain at 10% (ideal double-6 = 12%); Diamond Hunk chain BiS with skill speed roll (~4%)", source: "Pulse", date: "2026-09-08"}
  - {tier: 4, target: "Happy Hour runs: Serrated Rex Rings for the characters", source: "Griffy", date: "2026-09-27"}
  - {tier: 5, target: "S-tier RNG items: Tax Ledger 0/8, Sneaky Cap 0/5, Super Soda 0/5", source: "Griffy (older: 2022-09 tier list)", date: "2022-09-24"}
now_path: "dungeons.progress"
objective: {rung: 1, now: 451000, target: 490000, eta_days: null}
check: {cadence: weekly, who: "UNASSIGNED (DK runs it: Autistomatic is DK)", look_at: "Happy Hour, flurbo balance, daily world boss party"}
method:
  - {rule: "Divine Knight for party dungeons (auto Shockwave Slash works in dungeons); Arcane Cultist can come close", source: "Griffy", date: "2026-08-03 / 2025-12-08"}
  - {rule: "daily world boss in a maxed party; teleporting multiplies boss HP and loot chance; Pulse skips dungeon runs this way", source: "Pulse", date: "2026-09-08"}
  - {rule: "wait for a full group: more players = more flurbos", source: "Griffy", date: "2025-12-08"}
  - {rule: "ballot: flower bow dungeon drops vote helps keychain rolls (world bosses drop flower bows)", source: "Pulse", date: "2026-09-03"}
buffs: []
triggers:
  - {when: "rank 45 reached", then: "next rank target from Toolbox rankReq"}
  - {when: "Happy Hour live", then: "join carried runs, spend credits on upgrades"}
stall: {pulls_no_progress: 4, eta_over_days: 45}
tasks:
  - {kind: multiplier, do: "Spend flurbos on weapon power then class XP / accuracy", stat: "dungeon dmg", gain_pct: null, unblocks: [], source: "Griffy 2026-10-04", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: routine, do: "Daily world boss in a full party (Tastic's world boss job)", stat: "keychain rolls", gain_pct: null, unblocks: [], source: "Pulse 2026-09-08", active_min: 5, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Happy Hour: Serrated Rex Rings", stat: "rings", gain_pct: null, unblocks: [], source: "Griffy 2026-09-27", active_min: 20, wait_hr: null, cost: null, urgent: false}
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
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: rank 45, progress 546,773 of 600,000 (rankReq) to 46; flurbos 2,034; credits 11,938; Weapon Power 50, Class Exp 24, Accuracy 50
# r3 (keychain) and r4 (Serrated Rex Rings) have no driver: no keychain or ring roll path in the parsed save
# FLAGS for spec review (ladder not changed): r1 passed (rank 45 reached; next is 46 at 600K); objective now-numbers stale (546,773 of 600,000, not 451K of 490K); r2 flurbo count stale (2,034 now, not 14.9K)
stages:
  - {stage: "Late W6", label: "Dungeon rank 44 -> 45", note: "Ladder r1 (Toolbox rankReq); trigger says next rank target comes from rankReq", source: "Toolbox 2026-11-28", date: "2026-11-28",
     drivers: [{name: "Dungeon rank", data: "account.dungeons.rank", target: 45}, {name: "Rank progress", data: "account.dungeons.progress"}]}
  - {stage: "Late W6", label: "Flurbos into weapon power, then class XP and accuracy", note: "Ladder r2: not Mega Crit gambling", source: "Griffy 2026-10-04", date: "2026-10-04",
     drivers: [{name: "Flurbos", data: "account.dungeons.flurbos"}, {name: "Weapon Power level", data: "account.dungeons.upgrades.0.level"}, {name: "Class Exp level", data: "account.dungeons.upgrades.2.level"}, {name: "Accuracy level", data: "account.dungeons.upgrades.5.level"}]}
  - {stage: "Early W7", label: "-7 keychain at 10% (ideal double-6 = 12%)", note: "Ladder r3: Diamond Hunk chain BiS with a skill speed roll (~4%); daily world boss in a full party for rolls", source: "Pulse 2026-09-08", date: "2026-09-08",
     drivers: []}
  - {stage: "Early W7", label: "Happy Hour runs: Serrated Rex Rings for the characters", note: "Ladder r4", source: "Griffy 2026-09-27", date: "2026-09-27",
     drivers: []}
  - {stage: "Mid W7", label: "S-tier RNG items: Tax Ledger 8, Sneaky Cap 5, Super Soda 5", note: "Ladder r5; tier list is 2022 (old)", source: "Griffy 2022-09-24", date: "2022-09-24",
     drivers: [{name: "Tax Ledger", data: "account.dungeons.rngItems.6.level", target: 8}, {name: "Sneaky Cap", data: "account.dungeons.rngItems.28.level", target: 5}, {name: "Super Soda", data: "account.dungeons.rngItems.38.level", target: 5}]}
```
<!-- STAGES:END -->
