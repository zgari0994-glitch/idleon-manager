---
name: summoning
description: Summoning: state, how it works, links, plan, today
---
# Summoning

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: world-6/summoning (guide L154)
- AutoReview: Summoning
- Planner: model/summoning.py
- Creator rows: 416
- Findings: none
- Checklist: [[summoning]]: where points go, what to push now, the plan
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Teal Summoning (unlocked by Chucklemire): win the Teal battles, artifact find + damage first"
coverage: partial   # audit 2026-11-28: r1 Nocturne fight winnable battles, r2 Griffy Slime Splits; r3 already Griffy
ladder:
  - {tier: 1, target: "Teal battles: win all 18 (9 won 2026-11-29; next Maple 18.50x DMG, Mr. K 1.81x artifact find): Danny 9.75x DMG, Monty 1.59x artifact find, Rhea +17.5% DR...", source: "AutoReview", date: "2026-11-27"}
  - {tier: 2, target: "Unlock the 11 locked upgrades (Teal Tirade, Teal Knowledge, Glombolic Units...)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Endless 100 -> more (Griffy pushed from 357 on his account)", source: "Griffy", date: "2026-07-29"}
objective: {rung: 1, now: "9 of 18 Teal wins (save 20261129T1453)", target: "18 of 18 Teal wins", eta_days: null}
now_path: "summoning.careerWins.7"   # Teal = colour 7; live each pull (Zack 2026-11-29: card said 0 while he had 9)
check: {cadence: daily, who: "Autistocat", look_at: "essence spend, Teal battle attempt, endless"}
buffs:
  - {source: "White Essence Champ 425 + essence upgrades", world: 6, owned: true, now: null, next: null, owner: "Autistocat"}
triggers:
  - {when: "Monty/Jojo/Mr. K won", then: "tell sailing (Autisticles): artifact odds change"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: unlock, do: "Win the next Teal battle (read live: summoning.allBattles[7]); buy essence upgrades that raise army DMG/HP", stat: "army power", gain_pct: null, unblocks: ["sailing"], source: "AutoReview", active_min: 5, wait_hr: null, cost: null, urgent: false}
# GAP: no creator Teal order. Fixed 2026-11-29: stale jobs.yaml Teal locked row removed, now read live.
# audit 2026-11-28: r1 Teal battles: Nocturne 2024-06-02 nm8jjcf_LAM 00:26:44 (fight battles you can win, hearts back). Per-battle rewards = game data.
# audit 2026-11-28: r2 Unlock 11 upgrades: Griffy 2026-07-19 aUdMKlRf_v4 00:21:45 (Slime Splits first, stronger-unit upgrades fine). Griffy 2026-02-21 jvcxwsBebQI 00:10:14 Teal got 6 rounds, no new upgrades. Full unlock order = my read.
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
# T257 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview does not rate Summoning here); rows from the approved GOAL ladder above
# Save 20261220T1548: Teal 9 of 18 won (next Maple and her Nostalgic Spearfish, 18.50x DMG, difficulty 400; then Mr. K 1.81x artifact find); all 11 Teal upgrades at level 1+ (Teal Tirade 285, Teal Knowledge 254, Glombolic Units 88); endless 114; army DMG 4.49e13, HP 1.01e13; 212 wins total
# FLAGS for spec review (ladder not changed): r2 passed (no Teal upgrade still locked); objective still matches (9/18). Endless target 350 is Pulse's number for 1-3 shells (11-12, 11-16), not in the ladder
stages:
  - {stage: "Late W7", label: "Teal battles: win all 18, artifact find + damage first", note: "Ladder r1; fight the battles you can win (Nocturne 2024-06-02)", source: "AutoReview", date: "2026-11-27",
     drivers: [{name: "Teal wins", data: "account.summoning.careerWins.7", target: 18}, {name: "Maple (next Teal battle) won", data: "account.summoning.allBattles.7.9.won"}, {name: "Mr. K (1.81x artifact find) won", data: "account.summoning.allBattles.7.10.won"}, {name: "Army damage", data: "account.summoning.armyDamage"}, {name: "Army health", data: "account.summoning.armyHealth"}]}
  - {stage: "Mid W7", label: "Unlock the locked Teal upgrades (Teal Tirade, Teal Knowledge, Glombolic Units...)", note: "Ladder r2; Slime Splits first (Griffy 07-19)", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Teal Tirade level", data: "account.summoning.upgrades.7[name=Teal_Tirade].level"}, {name: "Teal Knowledge level", data: "account.summoning.upgrades.7[name=Teal_Knowledge].level"}, {name: "Glombolic Units level", data: "account.summoning.upgrades.7[name=Glombolic_Units].level"}]}
  - {stage: "Late W7", label: "Endless 100 -> more (toward 350)", note: "Ladder r3 (Griffy pushed from 357); Pulse 11-12: 350 gives 1-3 shells", source: "Griffy", date: "2026-07-29",
     drivers: [{name: "Highest endless level", data: "account.summoning.highestEndlessLevel", target: 350}]}
```
<!-- STAGES:END -->
