---
name: tesseract
guide_written: 2026-12-22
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

<!-- GUIDE (Claude, T273 2026-12-22: read this part; claims are at the bottom) -->
## Goal
- 3,700 total levels for Jewel of Eternal Energy (Will309 2026-12-10 0NVSqow7ohc). Live numbers: `model/batch2_review.py` tesseract.

## How it works
- Hoarding upgrades pay per power of 10 HELD, so spending has a cost. The spend plans keep 10% of any pile with a Hoarding upgrade on it (Zack asked for this Dec 22, 10% is my read; batch3_review.KEEP). Talents that say 'ever collected' (Wraith Overlord, Dustwalker, Tachyon Truth) don't drop when you spend.
- Discounted buys: Daily Shopping Spree makes the first 32 masterclass buys a day 80% cheaper (32 at his talent level). One pool for armory, Grimoire, Compass and Tesseract (Toolbox getMasterclassDiscountsLeft, game option 480). While any are left the save shows the discounted price, so a walk past them must use 5x. It goes to [[royal_armory]] first.
- Unlocks count total levels, so cheap levels count the same as expensive ones. Colors don't trade, so spending one color doesn't slow another.
- Hoarding upgrades pay per power of 10 of tachyons held. Spending part of a color barely moves them.

## What matters at each stage
- Here now: cheap levels to the next unlock, then the optimizer's order. My read.
- Astrology Cultism matters: Pulse wants it up for carry cap (hM-HC11gshI 00:13:54). Then Inviting a Plus One past 200 (00:14:26).
- After the spend: tachyons are the limit, so Cat needs active Arcanist farming to reach 3,700.

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Plan
- Live decision: `brain/review.yaml` (Tesseract).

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

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (35, newest first)
### 2026
- Push Tesseract to 2,000 upgrades for this jewel. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Tesseract only 1000 which is OK since Arcane Basics picked up; pick up Jewel of the North Winds for another thousand; push to 2K. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Push Tesseract to 3,700 for the next Jewel. (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- Tesseract underdeveloped at about 1800; push to 3700 for Jewel of Eternal Energy which basically doubles it. (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- Farm 1,000 rocks on Arcane Cultist to unlock AFK time candy farming. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Use dense maps; Bored Beans is his first target for farming arcane rocks. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Arcane Crystals only level in Arcanist form, per map, but the map bonus helps every character. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Arcane Cultist talent opens the Tesseract which upgrades Arcanist form like Death Bringer's; also boosts tackies. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Ghastly Powers gives Arcanist damage and attack speed per 100 Tesseract upgrades; only matters inside Arcanist form. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Build up the Arcane Cultist drop rate crystal on Flombeige before Royal Guardian settles there. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- Farm Flombeiges on Arcane Cultist to increase the drop-rate multiplier before Royal Guardian farms statues there. (Pulse 2026-11-15, [hSzyEAfqjMM 00:01:33](https://youtu.be/hSzyEAfqjMM?t=93))
- He tentatively plans two or three days of Arcane Cultist preparation. (Pulse 2026-11-15, [hSzyEAfqjMM 00:01:55](https://youtu.be/hSzyEAfqjMM?t=115))
- Do a 2-minute claim on one character while the rest actively farm something to boost the left-side stats, then buy upgrades. (Pulse 2026-10-20, [QoNVVZXJwcg 00:10:39](https://youtu.be/QoNVVZXJwcg?t=639))
- He wants the claim multiplier around 50x before doing his really big claims from his two Arcane Cultists; he should be pushing the 2-minute claims. (Pulse 2026-10-20, [QoNVVZXJwcg 00:11:09](https://youtu.be/QoNVVZXJwcg?t=669))
- Level-200 talents should accelerate alchemy and unlock Prisma progression for cooking before further world pushing. (Griffy 2026-09-21, [KHuU392EW-4 01:08:51](https://youtu.be/KHuU392EW-4?t=4131))
- Ten fragments create one Prisma bubble that boosts a passive small alchemy bubble or jade-gain passive small bubble. (Griffy 2026-09-21, [KHuU392EW-4 00:24:53](https://youtu.be/KHuU392EW-4?t=1493))
- The arcade Prisma bonus affects Prisma bubbles. (Griffy 2026-09-21, [KHuU392EW-4 00:43:31](https://youtu.be/KHuU392EW-4?t=2611))
- Massavon is really strong drop rate; crossfire and emperor gamut are whatever. (Pulse 2026-09-13, [hM-HC11gshI 00:13:23](https://youtu.be/hM-HC11gshI?t=803))
- Prisma is a big deal; get to 10 or 11 by end of the week. (Pulse 2026-09-13, [hM-HC11gshI 00:13:23](https://youtu.be/hM-HC11gshI?t=803))
- Get astrology up as it feeds into the carry cap tech. (Pulse 2026-09-13, [hM-HC11gshI 00:13:54](https://youtu.be/hM-HC11gshI?t=834))
- Fractal tests can probably get to about 40. (Pulse 2026-09-13, [hM-HC11gshI 00:13:54](https://youtu.be/hM-HC11gshI?t=834))
- Make sure to get attackons up. (Pulse 2026-09-13, [hM-HC11gshI 00:13:54](https://youtu.be/hM-HC11gshI?t=834))
- Inviting plus one works like other percent links; get above 200 (205 or 210) to chance spawn an extra mob and speed everything. (Pulse 2026-09-13, [hM-HC11gshI 00:14:26](https://youtu.be/hM-HC11gshI?t=866))
- One drops is one of the most important upgrades; try to get to about 1200. (Pulse 2026-09-13, [hM-HC11gshI 00:14:56](https://youtu.be/hM-HC11gshI?t=896))
- Extra damage from high power is big for progression as is critical damage which is overlooked; push both. (Pulse 2026-09-13, [hM-HC11gshI 00:14:56](https://youtu.be/hM-HC11gshI?t=896))
- Arcane Cultist has no equivalent talent-point source for Royal Guardian. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:16:39](https://youtu.be/IbKDBxBJRzQ?t=999))
- Leveling crystals and placing them correctly enables very strong farming setups. (Griffy 2026-08-03, [ypb7kpQov30 00:06:07](https://youtu.be/ypb7kpQov30?t=367))
- Place AFK and drop-rate crystals around Clammies and Moon Men for golden cake farming. (Griffy 2026-08-03, [ypb7kpQov30 00:06:07](https://youtu.be/ypb7kpQov30?t=367))
- Place an AFK crystal at green mushrooms for kill farming. (Griffy 2026-08-03, [ypb7kpQov30 00:06:07](https://youtu.be/ypb7kpQov30?t=367))
- Place a drop-rate crystal at frogs to improve drop rate and Zenith cluster farming. (Griffy 2026-08-03, [ypb7kpQov30 00:06:37](https://youtu.be/ypb7kpQov30?t=397))
- Tesseract supplies Prisma bubble bonuses and double gold-food and statue drop chances that can become major account sources. (Griffy 2026-08-03, [ypb7kpQov30 00:05:36](https://youtu.be/ypb7kpQov30?t=336))
- Crystal setups can generate massive green mushroom kill counts. (Griffy 2026-08-03, [ypb7kpQov30 00:06:07](https://youtu.be/ypb7kpQov30?t=367))
- Arcane Rocks function like Deathbringer bones for Arcane Cultist's masterclass system. (Griffy 2026-08-03, [ypb7kpQov30 00:15:16](https://youtu.be/ypb7kpQov30?t=916))
- Rift Hive Mind gives 50% Prisma bonus multiplier and fifty fragments equivalent to five Prisma bubbles. (Griffy 2026-07-19, [8C9vFwK6bUg 00:35:51](https://youtu.be/8C9vFwK6bUg?t=2151))
### 2025
- Move to another map rather than lingering beyond the threshold on ramps or Zeff. (Griffy 2025-11-28, [fo2WwEKsty0 00:35:08](https://youtu.be/fo2WwEKsty0?t=2108))
<!-- CLAIMS:END -->
