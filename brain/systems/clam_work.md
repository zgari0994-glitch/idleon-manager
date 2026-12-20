---
name: clam_work
description: Clam Work: state, how it works, links, plan, today
---
# Clam Work

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/clam-work (guide L168)
- AutoReview: Clam Work
- Planner: model/w7minis.py
- Creator rows: 34
- Findings: none
- Open gaps: 8: What is this character working toward for the account goal | 20: How to push Clam Work (likely active) | 24: Siege Breaker forge AFK: which map (Zack guesses Green Mushrooms) + how it works
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # pearls -> Clam Work upgrades; Scurge points -> Reckoning / Even Better / Pollen Faction
goal: "Totle (Voidwalker) AFKs clams and rerolls into Pure Pearls; Tastic runs active clams when needed; Scurge: Reckoning + Even Better together, Pollen Faction long term"
coverage: partial
ladder:
  - {tier: 1, target: "Multi-Scalping Lv23 now (331K pearls), Frugality next (374K)", source: "my read (costs from parser; no creator first-page order)", date: "2026-11-28"}
  - {tier: 2, target: "Scurge: Reckoning + Even Better together, 1 in Cost Dissolving, Self Affliction as high as still one-shots; hold Pearl Infection until ~100 (50 if drop rate is low); Pollen Faction = long-term top", source: "Pulse 2026-10-19 DiimMepKdIs 00:13:37 (older: 2026-10-16 wL0qRyP7GGU 00:15:16-00:16:42)", date: "2026-10-19"}
  - {tier: 3, target: "Worker class 9 (Menagerie boost), then 10; 11-12 slower", source: "Pulse 2026-11-12 6sAjlzBW2sk 00:18:38 + 2026-10-16 wL0qRyP7GGU 00:11:16 (10M promotion / 12.5% unverified)", date: "2026-11-12"}
now_path: "clamWork.ownedPearls"
objective: {rung: 1, now: "445K pearls, worker class 2, Scurge Lv1 (0 points)", target: "Multi-Scalping Lv23", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "clamWork pearls vs next upgrade costs", split: {afk: "Autistotle", active: "Autistastic"}}   # split: Zack 2026-11-28 (AFK moved Tachio -> Totle 2026-11-28: Tachio is a Beginner, creator setup = Void Walker)
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy Multi-Scalping Lv23 (331K pearls) now", stat: "multikill", gain_pct: null, unblocks: [], source: "parser cost, my read", active_min: 1, wait_hr: null, cost: "331K pearls", urgent: false}
  - {kind: routine, do: "Totle: after each AFK session on clams, reroll the loot into Pure Pearls (bug: no Pure Pearl benefit unless rerolled into)", stat: "pearls", gain_pct: null, unblocks: [], source: "Pulse 2026-10-16 R2Tm1pY_1Ls 00:16:16-00:16:42; Griffy 2026-08-03 ypb7kpQov30 00:12:24", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: routine, do: "Tastic: active Clam Work on the Royal Guardian when needed (Orb of Remembrance stacking)", stat: "pearls", gain_pct: null, unblocks: [], source: "Pulse 2026-10-19 DiimMepKdIs 00:14:52-00:15:39", active_min: 30, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Print the Clam Work resource on an early worker class before running (bigger print)", stat: "greenstack", gain_pct: null, unblocks: [greenstacks], source: "Pulse 2026-10-31 6JgdYbiEKus 00:05:07", active_min: null, wait_hr: null, cost: null, urgent: false}
# creator rule of thumb: half active, half park. Active on Royal Guardian, AFK on Void Walker + reroll (Pulse 2026-10-16/10-19, Griffy 2026-08-03). Arcane Cultist only for earlier accounts / low drop rate, ~12 clams on map (Pulse 2026-10-19 00:15:22).
# Pollen Faction is a Scurge upgrade, not first page: gives more pearls that feed the first page (Pulse 2026-10-19 00:13:46).
# fan (DigitalTQ 2026-06-18): first page = Pearl Value, Clam Comrades, Lucky Day, Multi-Scalping, Frugality, Pure Pearls (base 2M).
# gap: WAITING CREATOR: first-page buy order (Batch 3 search).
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
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above (r1 order = my read, approved), then guidance claims
# Save 20261220T1548: worker class 4 (promotion 1B pearls, 8.3% chance), 9 pearls owned, all 9 first-page upgrades at 0; Scurge level 0 (10 of 50 EXP), all Scurge upgrades 0, only Reckoning open
# Pollen Faction (ladder r2 long-term top) is not in the parsed Scurge list, so no driver for it
# FLAGS for spec review (ladder not changed): r1 doesn't match the save (Multi-Scalping 0, not 23; 9 pearls vs 331K; first page looks reset after promotions to class 4, my read); objective now-numbers stale (class 4, not 2; Scurge 0, not 1)
stages:
  - {stage: "Early W7", label: "Multi-Scalping 23, then Frugality", note: "Ladder r1 (order my read; no creator first-page order)", source: "my read (approved ladder)", date: "2026-11-28",
     drivers: [{name: "Multi-Scalping level", data: "account.clamWork.upgrades.3.level", target: 23}, {name: "Frugality level", data: "account.clamWork.upgrades.4.level"}]}
  - {stage: "Mid W7", label: "Scurge 100 on Reckoning", note: "Ladder r2: most green pearls into Reckoning, Self Affliction as high as still one-shots, 1 in Cost Dissolving; hold Pearl Infection until about 100 (50 if drop rate is low)", source: "Pulse 2026-10-16 wL0qRyP7GGU 00:15:53", date: "2026-10-16",
     drivers: [{name: "Scurge level", data: "account.clamWork.scurge.level", target: 100}, {name: "Reckoning level", data: "account.clamWork.scurge.upgrades.0.level"}]}
  - {stage: "Late W7", label: "Even Better, most currency into it", note: "Ladder r2: Reckoning + Even Better together once Even Better opens (Scurge 50)", source: "Pulse 2026-10-19 DiimMepKdIs 00:13:37", date: "2026-10-19",
     drivers: [{name: "Even Better unlocked", data: "account.clamWork.scurge.upgrades.4.unlocked", target: true}, {name: "Even Better level", data: "account.clamWork.scurge.upgrades.4.level"}]}
  - {stage: "Late W7", label: "Worker class 9 (Menagerie boost), then 10", note: "Ladder r3; 11-12 slower, 12 is the hidden top (Pulse 2026-10-19 DiimMepKdIs 00:12:49)", source: "Pulse 2026-11-12 6sAjlzBW2sk 00:18:38", date: "2026-11-12",
     drivers: [{name: "Worker class", data: "account.clamWork.workerClass", target: 9}]}
```
<!-- STAGES:END -->
