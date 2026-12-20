---
name: super_talents
description: Super talents (both presets): state, how it works, links, plan, today
---
# Super talents (both presets)

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: UNASSIGNED
- Toolbox: none mapped
- AutoReview: not rated
- Planner: model/supertalents.py
- Creator rows: 0
- Findings: none
- Open gaps: 3: Plan Topher's Super CHOW rebuild (13 now): which maps first. Settled: counts only on him, WOWs skipped (findings/death_note_two_dbs.md) | 27: Held until transcripts reviewed; Blue Ribbon was an AutoReview target, not Griffy-certified
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 8 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # efficiency and kill scaling on every character
goal: "Every open super point spent on the creator pick for that preset; wrong supers reset (about 70 resets, only for a wrong super)"
coverage: sourced   # model/supertalents.py: Griffy 2025-11-28 fo2WwEKsty0 + Pulse 2026-09
ladder:
  - {tier: 1, target: "Reset supers left from old classes (Topher Siege Breaker slots; Totle Extra Bags / Happy Dude not in tree)", source: "Zack rule 2026-11-21", date: "2026-11-21"}
  - {tier: 2, target: "Spend open points in the planner's sourced order (e.g. Tastic Brute Efficiency on skilling)", source: "Griffy + Pulse", date: "2025-11-28"}
  - {tier: 3, target: "More points: Lunarheim lore (+1 Super Talent PTS, Spelunking goal); RG own talents after 290 more Royal Armory levels", source: "Toolbox + Griffy/Pulse", date: "2026-08"}
objective: {rung: 1, now: "Topher + Totle have wrong supers", target: "0 wrong supers", eta_days: null}
check: {cadence: daily, who: "every character (own presets)", look_at: "cards4 Spend: Super talents lines (model/supertalents.py)"}
buffs: []
triggers:
  - {when: "Royal Armory total levels +290", do: "RG supers unlock: Pit of Pages, Marble, Orb, Regal Intervention, Warbound Politics"}
  - {when: "Lunarheim lore boss down", do: "+1 point on every character, spend per planner"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Topher: reset the Siege Breaker supers, re-super per DB list", stat: "DB kills", gain_pct: null, unblocks: [], source: "model/supertalents.py", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Totle: reset Extra Bags (fight) and Happy Dude (skill), then spend", stat: "Maestro", gain_pct: null, unblocks: [], source: "model/supertalents.py", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Tastic: super Brute Efficiency (skilling preset)", stat: "efficiency", gain_pct: null, unblocks: [], source: "Griffy+Pulse", active_min: 1, wait_hr: null, cost: null, urgent: false}
# Tachio holds 4+4 points: no sourced Beginner pick (held until next master class, Griffy). lookup.py has no super_talents system (gap).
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
# T257 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview does not rate super talents); rows from the approved GOAL ladder above
# Save 20261220T1548: model/supertalents.py finds 0 supers on talents outside the character's tree; planner open points Zemo 2, Cat 2, Ticles 1, Tastic 1, Tacular 2, Totle 1, Matic 1, Topher 2, Tachio 8; the save's superTalentLeftToSpend says Zemo 2, Cat 2, Ticles 2, Tachio 3, rest 0; Lunarheim boss defeated; Royal Armory 457 levels (next shelf 480)
# FLAGS for spec review (ladder not changed): r1 passed (0 wrong supers; Topher is a Death Bringer now, Tastic a Royal Guardian, so the r1/r2 examples are stale); objective stale; r3 Lunarheim point passed; planner open points don't match the save's superTalentLeftToSpend (Ticles, Tachio, Topher and 4 others differ); r3 "+290 armory levels" was counted from 230, armory is 457 now
stages:
  - {stage: "Early W7", label: "Reset supers left from old classes", note: "Ladder r1; no save path, checked with model/supertalents.py (0 found)", source: "Zack rule", date: "2026-11-21",
     drivers: []}
  - {stage: "Mid W7", label: "Spend open super points in the planner's sourced order", note: "Ladder r2; super talents S+ (Pulse 09-25)", source: "Griffy + Pulse", date: "2025-11-28",
     drivers: [{name: "Zemo super points left", data: "characters.0.superTalentLeftToSpend"}, {name: "Cat super points left", data: "characters.1.superTalentLeftToSpend"}, {name: "Ticles super points left", data: "characters.2.superTalentLeftToSpend"}, {name: "Topher super points left", data: "characters.9.superTalentLeftToSpend"}, {name: "Tachio super points left", data: "characters.10.superTalentLeftToSpend"}]}
  - {stage: "Late W7", label: "More points: Lunarheim lore +1; RG own talents after more Royal Armory levels", note: "Ladder r3; RG talents need the lower armory shelves (Pulse 08-26)", source: "Toolbox + Griffy/Pulse", date: "2026-08",
     drivers: [{name: "Lunarheim boss defeated", data: "account.spelunking.loreBosses.5.defeated"}, {name: "Royal Armory total levels", data: "account.royalGuardian.armory.totalLevels"}]}
```
<!-- STAGES:END -->
