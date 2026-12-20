---
name: grimoire
description: Grimoire: state, how it works, links, plan, today
---
# Grimoire

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autiszemo
- Toolbox: class-specific/grimoire (guide L194)
- AutoReview: The Grimoire
- Planner: model/grimoire.py
- Creator rows: 68
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: blocker   # masterclass duty (Zemo + Topher)
goal: "Total Grimoire upgrades 3,043 -> 3,150 to unlock Talents for Me, not for Thee; damage + accuracy first (Griffy)"
coverage: sourced
ladder:
  - {tier: 1, target: "3,150 total upgrades (unlocks Talents for Me, not for Thee, 40.2K type-2 bones)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Damage + accuracy so AFK Info hits the target map", source: "Griffy", date: "2026-10-16"}
  - {tier: 3, target: "4,100 then 4,600 total; Ribbon Winning 32 -> 50, Grey Tome Book 50 -> 90", source: "AutoReview", date: "2026-11-28"}
now_path: "grimoire.totalUpgradeLevels"
objective: {rung: 1, now: "3,043", target: "3,150", eta_days: null}
check: {cadence: daily, who: "Autiszemo", helpers: ["Autistopher"]   # Zack 2026-11-28: Zemo owns, Topher bench only if a hard push needs him
, look_at: "total upgrades, bones 309M/290M/291M/1.58B"}
buffs: []
triggers:
  - {when: "Grimoire not a top-10 need", then: "Death Bringers move to Spelunking (CLAUDE.md masterclass rule)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy every affordable level now (about 11 first levels: 6 on bone type 0, 3 on type 1, 2 on type 2), then farm bones toward 3,150 (107 levels)", stat: "total upgrades", gain_pct: null, unblocks: [], source: "AutoReview + Griffy 2026-10-16 yxgmoZQ59mY 00:46:35", active_min: 10, wait_hr: null, cost: null, urgent: true}
  - {kind: routine, do: "Charred Bones at peak gravestone count, just before expiry", stat: "bones", gain_pct: null, unblocks: [], source: "Griffy 2026-10-16 yxgmoZQ59mY 00:52:00", active_min: 5, wait_hr: null, cost: null, urgent: false}
# Filled 2026-11-28: bones 309M/290M/291M/1.58B by type 0-3; type 3 has no open upgrade. 107 levels is not affordable today, it's a bone grind
# GAP: per-level cost growth + locked unlock conditions not in parser
```
<!-- GOAL:END -->

<!-- STAGES:START -->
```yaml
# T247 queue 96 stages block. Stage tag per row = my read (creators named no AutoReview stage); rows from the approved GOAL ladder above + KB section 28
# Ladder totals 3,150 / 4,100 / 4,600 are long passed (7,136 total on 20261220T1548); Grey Tome Book 90 (AutoReview 11-28) still open at 81
stages:
  - {stage: "Early W6", label: "Account-wide skulls", note: "Total levels unlock the all-character skulls: Experience 1,475, Damage 3,750, Talent 4,600 (max 30), Droprate 5,600", source: "KB 28 (Toolbox game data)", date: "2026-11-13",
     drivers: [{name: "Total Grimoire levels", data: "account.grimoire.totalUpgradeLevels"}, {name: "Skull of Major Talent level", data: "account.grimoire.upgrades.39.level", target: 30}]}
  - {stage: "Mid W6", label: "Damage + accuracy", note: "Damage and accuracy first so AFK Info hits the target map", source: "Griffy", date: "2026-10-16",
     drivers: [{name: "Wraith Damage level", data: "account.grimoire.upgrades.0.level"}, {name: "Wraith Accuracy level", data: "account.grimoire.upgrades.1.level"}, {name: "Skull of Major Damage level", data: "account.grimoire.upgrades.35.level"}]}
  - {stage: "Late W6", label: "Grey Tome Book + next unlock", note: "Grey Tome Book 50 -> 90; buy cheap levels anywhere to reach the next unlock sooner (bones are the bottleneck)", source: "AutoReview 2026-11-28; Discord 2025-03-08 (older)", date: "2026-11-28",
     drivers: [{name: "Grey Tome Book level", data: "account.grimoire.upgrades.17.level", target: 90}, {name: "Next unlock at total levels", data: "account.grimoire.nextUnlock.unlockLevel"}]}
```
<!-- STAGES:END -->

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
