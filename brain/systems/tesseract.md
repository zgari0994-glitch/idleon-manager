---
name: tesseract
description: Tesseract: state, how it works, links, plan, today
---
# Tesseract

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: class-specific/tesseract (guide L196)
- AutoReview: The Tesseract
- Planner: model/tesseract.py
- Creator rows: 32
- Findings: tesseract_plan
- Open gaps: 12: How to push Tesseract; it needs active play until ~1,000 of its currency (Zack)
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: masterclass   # Arcane Cultist only; Cat's masterclass duty
goal: "Raise total Tesseract levels to the next unlocks (2000 Jewel of the North Winds, 2050 Arcanist Damage IV)"
coverage: sourced
ladder:
  - {tier: 1, target: "2000 total levels (Jewel of the North Winds)", source: "data", date: "2026-11-28"}
  - {tier: 2, target: "Inviting a Plus One above 200 (extra mob spawn)", source: "Pulse", date: "2026-09-13"}
  - {tier: 3, target: "2-min claims until claim multi ~50x, then the big claims", source: "Pulse", date: "2026-10-20"}
  - {tier: 4, target: "2050 (Arcanist Damage IV), 2350 (Eternal Stream), 2600, 2750 (Fractal Tesseract)", source: "data", date: "2026-11-28"}
now_path: "tesseract.totalUpgradeLevels"
objective: {rung: 1, now: "1932 total levels", target: 2000, eta_days: null}
check: {cadence: daily, who: "Autistocat", look_at: "tesseract total levels + cheapest open upgrades"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy the cheapest open levels until 2000 total (68 to go): Ring Drops 1.02M, Arcanist Defence III 1.21M, Ethereal Opals 1.22M, Villager Indoctrination 1.38M, Fastcasting 1.76M...", stat: "total levels", gain_pct: null, unblocks: [], source: "parser costs", active_min: 5, wait_hr: null, cost: "~1M+ tachyons each", urgent: false}
  - {kind: multiplier, do: "Push Inviting a Plus One 48 -> 200+", stat: "extra mob chance", gain_pct: null, unblocks: [], source: "Pulse 2026-09-13 hM-HC11gshI 00:14:26", active_min: null, wait_hr: null, cost: "8.15M next", urgent: false}
# Tachyons: Purple 383M, Brown 1.58B, Green 644K, Red 1.59M, Silver 4.98K, Gold 0. Which color each upgrade costs isn't in the parser, so "affordable" is unverified. Pulse's "One drops ~1200" doesn't match a parser name.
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
# T257 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview rates The Tesseract inside the class sections, not as its own stage here); rows from the approved GOAL ladder above
# Save 20261220T1548: 2,773 total levels; Jewel of the North Winds 1, Arcanist Damage IV 202, Eternal Stream 30, Fractal Tesseract 12/50 (all ladder unlocks open); Inviting a Plus One 86 (max 300); next unlocks Jewel of Eternal Energy at 3,700, Arcanist Damage V at 5,400; tachyons 1.74e10 total
# FLAGS for spec review (ladder not changed): r1 passed (2,773 vs 2,000); r4 passed (2,050 / 2,350 / 2,600 / 2,750 all reached); objective stale (2,773, not 1,932); ladder has no rung past 2,750 (next unlock 3,700); r3 claim multi has no save path, left without drivers
stages:
  - {stage: "Mid W7", label: "2000 total levels (Jewel of the North Winds)", note: "Ladder r1", source: "data", date: "2026-11-28",
     drivers: [{name: "Total Tesseract levels", data: "account.tesseract.totalUpgradeLevels", target: 2000}, {name: "Jewel of the North Winds level", data: "account.tesseract.upgrades[name=Jewel_of_the_North_Winds].level"}]}
  - {stage: "Late W7", label: "Inviting a Plus One above 200 (extra mob spawn)", note: "Ladder r2; Pulse: 205-210", source: "Pulse", date: "2026-09-13",
     drivers: [{name: "Inviting a Plus One level", data: "account.tesseract.upgrades[name=Inviting_a_Plus_One].level", target: 200}]}
  - {stage: "Late W7", label: "2-min claims until claim multi ~50x, then the big claims", note: "Ladder r3; no save path for the claim multi", source: "Pulse", date: "2026-10-20",
     drivers: []}
  - {stage: "Late W7", label: "2050 (Arcanist Damage IV), 2350 (Eternal Stream), 2600, 2750 (Fractal Tesseract)", note: "Ladder r4", source: "data", date: "2026-11-28",
     drivers: [{name: "Total Tesseract levels", data: "account.tesseract.totalUpgradeLevels", target: 2750}, {name: "Fractal Tesseract level", data: "account.tesseract.upgrades[name=Fractal_Tesseract].level"}, {name: "Eternal Stream level", data: "account.tesseract.upgrades[name=Eternal_Stream].level"}]}
```
<!-- STAGES:END -->
