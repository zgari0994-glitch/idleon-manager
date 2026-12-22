---
name: sneaking
world: W6
guide_written: 2026-12-22
description: Sneaking: state, how it works, links, plan, today
---
# Sneaking

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistacular
- Toolbox: world-6/sneaking (guide L153)
- AutoReview: Sneaking
- Planner: model/sneaking.py
- Creator rows: 312
- Findings: sneaking_charm_rolls
- Open gaps: 19: Path to Sneaking Mastery 2 (Menagerie mission) | 33: Talent pushes must say HOW: Generational Gemstones 368 -> 372 is past the 299 book cap; Max Book checkout vs saving, what raises it | 34: Science Fancy Pen: where it comes from (Jade shop?) and cost | 35: Sneaking plan: mastery 1 -> 2, best-in-slot gear per character, what to target, charms (11 -> 23)
- Checklist: [[sneaking]]: mastery spend (he pushed mastery for the W7 shell job), upgrade order, Jade Emporium, ninja floors for gear, inventory keep/trash
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT synthesis 2026-11-28 batch 1 (claims DB, save 20261128T0256): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Break the floor-5 door with the flower stack + one breaker, fix charms, then climb masteries (now Mastery 2)"
coverage: sourced       # BiS gear not in claims (gap logged)
ladder:
  - {tier: 1, target: "floor-5 door: 8.9e20 of 4.0e23 HP (stack funeral flowers, swap to lotus, one breaker)", source: "Pulse", date: "2026-11-10"}
  - {tier: 2, target: "fix charms on all equipment (about half a week), symbols too", source: "Pulse", date: "2026-11-10"}
  - {tier: 3, target: "Mastery 2 -> 3 and up; new mastery bottom floor = sit for XP in black belts (~100 lv each)", source: "Pulse", date: "2026-11-03"}
  - {tier: 4, target: "gemstones up, Moissanite (bonuses from gemstones) 0 -> leveled; Pulse aims 100K on all", source: "Pulse 2026-11-10; Griffy 2026-04-23", date: "2026-11-10"}
  - {tier: 5, target: "Jade Emporium 43 -> 52 (Science Junk, Laboratory Bling among them)", source: "Griffy 2026-02-21 + 2026-01-29", date: "2026-02-21"}
objective: {rung: 1, now: 8.92e20, target: 4.0e23, eta_days: null}
check: {cadence: daily, who: "Autistacular", look_at: "flower stack, door HP, daily charm rolls (49 pristine left), sneaking window open while AFK"}
method:
  - {rule: "only one pusher/breaker; everyone else stacks funeral flowers on the floor", source: "Pulse", date: "2026-11-10"}
  - {rule: "funeral flowers only stack while the sneaking window is open: keep it open when AFK", source: "Pulse", date: "2026-11-03"}
  - {rule: "point spend: Sneak EXP + actions/hr first; buy upgrades with the discount active", source: "Griffy", date: "2026-11-07 / 2026-10-16"}
  - {rule: "Pristine Charms: best source is the W6 gem shop world bonus", source: "Pulse", date: "2026-11-05"}
  - {rule: "weak Fractal Island progress explains trouble at masteries 7-9", source: "Pulse", date: "2026-11-15"}
buffs:
  - {source: "Moon of Sneak (~500 reachable)", world: 7, owned: null, now: null, next: null, owner: "Autistacular"}
  - {source: "Land rank database stealth for ninja twins (exotic market)", world: 6, owned: null, now: null, next: null, owner: "Autistacular"}
triggers:
  - {when: "flower stack hits the door break point", then: "swap breaker to lotus and break the door"}
  - {when: "new mastery bottom floor", then: "black belts on everyone, sit for XP"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Keep the sneaking window open while AFK, stack flowers", stat: "door damage", gain_pct: null, unblocks: [], source: "Pulse 2026-11-03", active_min: 1, wait_hr: 24, cost: null, urgent: false}
  - {kind: routine, do: "Use daily charm rolls on the lowest charms", stat: "charm levels", gain_pct: null, unblocks: [], source: "Pulse 2026-11-10", active_min: 5, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Buy Sneak EXP / actions-per-hr upgrades with discount on", stat: "sneak EXP", gain_pct: null, unblocks: [], source: "Griffy 2026-11-07", active_min: 2, wait_hr: null, cost: null, urgent: false}
```
<!-- GOAL:END -->

<!-- GUIDE (Claude, T273 2026-12-22: read this part; claims are at the bottom) -->
## Zack's corrections (beat creators and math)
- 2026-12-16: Tachio's twin stays on the bottom floor for the secret hat. No twin placement help; he wants to know where to spend points.

## Goal
- Mastery 6 (Will309 2026-12-16 YP8s3zN6tSM), then 8 (Pulse 2026-11-12 6sAjlzBW2sk 00:17:23). Live numbers: `model/batch2_review.py` sneaking.

## How it works
- A new mastery resets the doors and scales their HP. Nunchakus damage doors, gloves find jade and items. With every twin on a nunchaku jade doesn't move (measured: flat from 12-21 to 12-22).
- Way of Bargain opens at Mastery 3 (Toolbox; locked on the 12-20 save, open on 12-21). Cost divisor = 1 + level/100 on every Ninja Knowledge upgrade (Toolbox getJadeUpgCost).
- Price Recession (Wind Walker, Tacular) also cuts these costs, so buy with it active (Griffy yxgmoZQ59mY 01:09:49).
- Charm and symbol rolls are counted as twins find items, 120 and 75 a day, and the first ones have the best odds (Toolbox). No looter = no rolls.

## What matters at each stage
- Here now (Mastery 3): Bargain first, then door damage, one looter. Order = my read, costs = Toolbox.
- Mastery 6 to 8: stack funeral flowers with yellow belts and one Taunting Mark, then swap to lotus and one breaker (Pulse glvAam8Mol8 00:01:06, 00:01:32).
- Mastery 7 to 9: weak Fractal Island hours slow this down (Pulse hSzyEAfqjMM 00:14:55).

## What to skip
- The optimizer's floor move for Tachio's twin (Zack's correction). Its gear swaps are marked unproven.

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Plan
- Live decision: `brain/review.yaml` (Sneaking).

## Today (written by the decision layer each pull)

## History and lessons (moved from Project memory 2026-11-21; dated state is history, live data wins)
- Daily check (Zack asked to remember), on Autistacular, decide every swap from data: Toolbox world-6/sneaking React state account.sneaking (players[].floor 0-indexed, equipment, inventory, itemsMaxLevel, dropList, gemStones). Confirm placement vs phase; flag KO or >10% detection; min-max gear (best Lotus/Rosaries/Silk Veil/Smoke Bomb on the stack, best gloves on looters, Scroll of Power on one ninja with Rosaries, only highest Gold item of each type kept, alone-belts Black/Yellow/Blue/Green only on a ninja alone); list trash + gems to use; phase gate to the next floor when stacked detection there is 10% or lower (Claude's call); Ninja Knowledge cheapest first, skip Star Sweeping; Jade Emporium buy when an item is ~1-2 days of jade (track jade day over day).
- LESSON: Lotus Flower stealth stacks per floor, so What-if "All together" is wrong for a split team; check "Alone" and live per-ninja detection.
- Item max levels (11-13): Charm 344, Gloves 235, Kunai 250, Nunchaku 300, Gemstone 300. Gem floors (wiki): Aquamarine 2, Malachite 4, Emerald 5, Garnet 6, Starite 9, Firefrost 10. Cheap Lv0 upgrades gated by Pillar Coral levels 1-15 (wiki).
- Floor drops: F2 Aquamarine/Smoke Bomb, F3 Meteorite/Blue Belt/Goodie Bag, F4 Scroll of Power/Gold Coin/Malachite, F5 Silk Veil/Gold Eye/Emerald, F6 Green Belt/Gold Coupon/Garnet, F7 Gold Dagger/Taunting Mark, F8 Leather Gloves/Yellow Belt/Shiny Smoke, F9 Lotus 19%/Gold Scroll 17%/Starite 3.2%, F10 Rosaries 20%/Chainmail Gloves 5%/Firefrost 6%, F11 Thundergloves, F12 Black Belt.
- History: 11-13 plan v2 = 10 stacked on F9, Autistachio F1 alone with Black + Yellow Belt (untied 11-13 with Time Sand). 12 pristine charms missing then, incl. Glowing Veil (1.4x Artifact Find), Bubblegum Law (1.25x KPK). Next Jade Emporium then: Science Fancy Pen 1.72e31.

<!-- STAGES:START -->
```yaml
# T264 queue 96 stages block. Stage tag per row = my read (no creator names sneaking stages); rows from the approved GOAL ladder above (Pulse + Griffy)
# Save 20261220T2226: 24 floors unlocked; door 5 at 4.03e23 of 4.0e23 (broken), doors through 11 past max, door 12 at 0 of 1.84e71; Ninja Mastery 2 (selected 2); charm max level 1,275, 86 daily charm rolls, 34 pristine rolls left, 17/23 pristine charms; Moissanite 184% (60.5% of max); Jade Emporium 45 unlocked (3 real left: Depth Charge Disposal, Optimal Optometry, Menagerie Maxxing, plus 4 UNDER CONSTRUCTION)
# FLAGS for spec review (ladder not changed): r1 passed (floor-5 door broken, doors through 11 broken), objective stale (8.92e20 -> 4.0e23); r5 target 52 counts 4 UNDER CONSTRUCTION slots, real max now 48; r5 "Science Junk" matches no emporium name; r2 "fixed charm" has no save field, drivers are charm level + rolls
stages:
  - {stage: "Early W7", label: "Break the floor-5 door (flower stack, one breaker)", note: "Ladder r1", source: "Pulse", date: "2026-11-10",
     drivers: [{name: "Door 5 HP dealt", data: "account.sneaking.doorsCurrentHp.4", target: 4.0e+23}, {name: "Floors unlocked", data: "account.sneaking.unlockedFloors"}]}
  - {stage: "Early W7", label: "Fix charms on all equipment, symbols too", note: "Ladder r2", source: "Pulse", date: "2026-11-10",
     drivers: [{name: "Charm max level", data: "account.sneaking.itemsMaxLevel[name=Charm].value"}, {name: "Pristine rolls left", data: "account.sneaking.remainingPristineRolls"}, {name: "Symbol rolls left", data: "account.sneaking.remainingSymbolRolls"}]}
  - {stage: "Mid W7", label: "Ninja Mastery 2 -> 3, black belts at the new bottom floor", note: "Ladder r3", source: "Pulse", date: "2026-11-03",
     drivers: [{name: "Ninja Mastery", data: "account.sneaking.ninjaMastery", target: 3}]}
  - {stage: "Mid W7", label: "Gemstones up, Moissanite leveled", note: "Ladder r4", source: "Pulse 2026-11-10; Griffy 2026-04-23", date: "2026-11-10",
     drivers: [{name: "Moissanite bonus %", data: "account.sneaking.gemStones[name=Moissanite].bonus"}, {name: "Aquamarine bonus %", data: "account.sneaking.gemStones[name=Aquamarine].bonus"}]}
  - {stage: "Mid W7", label: "Jade Emporium 43 -> 52", note: "Ladder r5", source: "Griffy 2026-02-21 + 2026-01-29", date: "2026-02-21",
     drivers: [{name: "Jade Emporium unlocked", data: "account.sneaking.totalJadeEmporiumUnlocked", target: 52}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (290, newest first)
**1 claims are newer than the guide above: recheck it.**
### No date (never beats a dated claim)
- Needs about another hour for 750 flies then craft bullets and hand them to Bandit Bob. (Griffy, [MTn3MS1e1PU 13:22:11](https://youtu.be/MTn3MS1e1PU?t=48131))
### 2026
- Plus pet gives 150x jade gain, 60x ninja stealth, 3.25x sneaky XP; sneaking bonuses not really needed. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Push sneaking to mastery six. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- Keeping golden items in top inventory slots because of sneaking symbols later. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Golden sneaking items work from inventory; only the highest of each counts. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Golden artifacts give bonus while sitting in inventory; unique so only highest level counts; no need to equip. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Farm silkveils when the next floor's untying cost or knockout is too high. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Jade emporium unlock extends laboratory event horizons to boost slab bonuses; wants it sooner and has enough line width (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Dropped level 40 nunchuck giving 178000 base damage versus 27k at level 31; with two sigils 569k per action (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Daily login matters for no meal left behind; may only be obtainable via a pack (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Farming silk veils and bombs to keep pushing until ready for lotus beads to unlock more characters (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Sneaking upgrades get a lot cheaper on Wind Walker and cheaper with max phones (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- No meal left behind: every 24 hours lowest meal above level two gets plus one level; only on days you play (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Pristine charms are rare permanent bonuses; got one giving 1.25x bigger non-miscellaneous stamp bonuses (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Weapon damage jumps hard per level, so a few nunchaku levels matter a lot. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Few nunchuck levels ramp damage massively; one level is about 5.1k difference (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Jade gain vial bonus: no one cares about sneaking. (Pulse 2026-11-20, [NfjrxaFR91w 0:0](https://youtu.be/NfjrxaFR91w?t=0))
- Push from Sneaking mastery seven to eight; he considers it easy nowadays. (Pulse 2026-11-16, [glvAam8Mol8 00:00:52](https://youtu.be/glvAam8Mol8?t=52))
- Use yellow belts with one Taunting Mark and a breacher; replace the breacher with more belts when seeking greater efficiency. (Pulse 2026-11-16, [glvAam8Mol8 00:01:06](https://youtu.be/glvAam8Mol8?t=66))
- Use Thunder Gloves to increase speed. (Pulse 2026-11-16, [glvAam8Mol8 00:01:23](https://youtu.be/glvAam8Mol8?t=83))
- Switch to lotuses when ready to break the door; he suspects his previous one-million buildup was excessive. (Pulse 2026-11-16, [glvAam8Mol8 00:01:32](https://youtu.be/glvAam8Mol8?t=92))
- Poor Fractal Island progression can explain difficulty pushing Sneaking masteries seven through nine. (Pulse 2026-11-15, [hSzyEAfqjMM 00:14:55](https://youtu.be/hSzyEAfqjMM?t=895))
- Use yellow belts and Taunting Mark to build the flower, then switch to a breaching setup to break the door. (Pulse 2026-11-15, [hSzyEAfqjMM 00:14:29](https://youtu.be/hSzyEAfqjMM?t=869))
- Sneaking mastery 8 is pretty easy nowadays; try pushing it. (Pulse 2026-11-12, [6sAjlzBW2sk 00:17:23](https://youtu.be/6sAjlzBW2sk?t=1043))
- Easier progress by going back to Mastery 7 or 6 and fixing everything; only one pusher is needed. (Pulse 2026-11-10, [rsgOxkgDcNg 00:09:16](https://youtu.be/rsgOxkgDcNg?t=556))
- Strategy: get everyone to push funeral flowers as high as possible then swap to lotus so the one breacher cracks the door. (Pulse 2026-11-10, [rsgOxkgDcNg 00:09:47](https://youtu.be/rsgOxkgDcNg?t=587))
- Spend about half a week fixing charms on all equipment; some are very low level. (Pulse 2026-11-10, [rsgOxkgDcNg 00:10:18](https://youtu.be/rsgOxkgDcNg?t=618))
- Fix charm symbols and equipment, then go back to Mastery 8 and blow it up. (Pulse 2026-11-10, [rsgOxkgDcNg 00:10:18](https://youtu.be/rsgOxkgDcNg?t=618))
- Mastery gemstones are a little low; aim for 100k on all because gemstone bonuses are so good. (Pulse 2026-11-10, [rsgOxkgDcNg 00:10:49](https://youtu.be/rsgOxkgDcNg?t=649))
- The biggest problem is the inventory charms; making life far harder than necessary for no reason. (Pulse 2026-11-10, [rsgOxkgDcNg 00:07:12](https://youtu.be/rsgOxkgDcNg?t=432))
- Gold charms scattered across slots is griefing yourself; fix it. (Pulse 2026-11-10, [rsgOxkgDcNg 00:08:45](https://youtu.be/rsgOxkgDcNg?t=525))
- Fill a full inventory with yellow belts, fill the rest with lotus, keep the taunting mob, and put the other character on yellow belts or lotus. (Pulse 2026-11-10, [rsgOxkgDcNg 00:09:16](https://youtu.be/rsgOxkgDcNg?t=556))
- Player is on a lazy setup: few on stealth, one on taunt, couple on flowers, a scroll thrown in, a couple pushing stealth on primaries. (Pulse 2026-11-10, [rsgOxkgDcNg 00:06:41](https://youtu.be/rsgOxkgDcNg?t=401))
- Jade Emporium is assumed pushed and there is nothing to teach on upgrades; omnis are good and funeral flowers pushed. (Pulse 2026-11-10, [rsgOxkgDcNg 00:10:49](https://youtu.be/rsgOxkgDcNg?t=649))
- Going back and fixing would likely progress further and faster than he does with his current setup. (Pulse 2026-11-10, [rsgOxkgDcNg 00:09:47](https://youtu.be/rsgOxkgDcNg?t=587))
- Each slot gets harder; the first slot is easiest to pump with simples. (Pulse 2026-11-10, [rsgOxkgDcNg 00:08:45](https://youtu.be/rsgOxkgDcNg?t=525))
- Third slot is the highest, first second-highest, second third-highest, with gold charms in random places; slots get harder to pump left to right. (Pulse 2026-11-10, [rsgOxkgDcNg 00:08:14](https://youtu.be/rsgOxkgDcNg?t=494))
- Wind Walker helps reduce Jade Emporium upgrade costs. (Griffy 2026-11-07, [__0_dvPFI_E 00:18:24](https://youtu.be/__0_dvPFI_E?t=1104))
- Sneaking experience and actions per hour are important upgrades. (Griffy 2026-11-07, [__0_dvPFI_E 00:53:47](https://youtu.be/__0_dvPFI_E?t=3227))
- A small master-class investment in jade multipliers and discounts helps advance the Jade Emporium. (Griffy 2026-11-07, [__0_dvPFI_E 00:39:24](https://youtu.be/__0_dvPFI_E?t=2364))
- The eventual Sneaking setup uses Silk Veil with a bead, though the bead is not yet available. (Griffy 2026-11-07, [__0_dvPFI_E 00:52:56](https://youtu.be/__0_dvPFI_E?t=3176))
- He wants the ninja-stealth upgrade to keep pushing Sneaking. (Griffy 2026-11-07, [__0_dvPFI_E 00:44:17](https://youtu.be/__0_dvPFI_E?t=2657))
- He pushes the next door after obtaining scarves and the golden charm. (Griffy 2026-11-07, [__0_dvPFI_E 00:53:13](https://youtu.be/__0_dvPFI_E?t=3193))
- Science Marker gives eight percent jade gain per crop. (Griffy 2026-11-07, [__0_dvPFI_E 00:18:36](https://youtu.be/__0_dvPFI_E?t=1116))
- Shrine Collective Agreement prevents shrines losing experience when moved. (Griffy 2026-11-07, [__0_dvPFI_E 00:18:44](https://youtu.be/__0_dvPFI_E?t=1124))
- Science Pen increases crop evolution. (Griffy 2026-11-07, [__0_dvPFI_E 00:18:54](https://youtu.be/__0_dvPFI_E?t=1134))
- Reinforced Science Pencil provides twenty percent total damage per crop. (Griffy 2026-11-07, [__0_dvPFI_E 00:19:23](https://youtu.be/__0_dvPFI_E?t=1163))
- He also invests in drop rate and nunchuck upgrades. (Griffy 2026-11-07, [__0_dvPFI_E 00:53:50](https://youtu.be/__0_dvPFI_E?t=3230))
- His 897 Slab items are insufficient to benefit from Jade Coin Magnetism or Essence Confetti. (Griffy 2026-11-07, [__0_dvPFI_E 00:19:08](https://youtu.be/__0_dvPFI_E?t=1148))
- Jade Coin Magnetism provides five percent jade gain per ten Slab items beyond one thousand. (Griffy 2026-11-07, [__0_dvPFI_E 00:18:58](https://youtu.be/__0_dvPFI_E?t=1138))
- He suggests silk and ball? now, with double bomb? or Lotus Flower? later; item names are unclear in the captions. (Griffy 2026-11-07, [__0_dvPFI_E 00:53:03](https://youtu.be/__0_dvPFI_E?t=3183))
- He illustrates 690 ninja upgrades making purchases 8.52-times cheaper alongside roughly double jade from Wind Walker. (Griffy 2026-11-07, [__0_dvPFI_E 00:53:29](https://youtu.be/__0_dvPFI_E?t=3209))
- Best way to get pristine charm bonuses is buying from the gem shop world bonus (world six); unchanged for about two years. (Pulse 2026-11-05, [zKLctkg2_VY 00:03:35](https://youtu.be/zKLctkg2_VY?t=215))
- Jade merit is a D tier pick; extra jade is not needed for sneaking right now. (Pulse 2026-11-05, [zKLctkg2_VY 00:03:05](https://youtu.be/zKLctkg2_VY?t=185))
- Some of the best things from sneaking are pristine charms but jade does not help get them. (Pulse 2026-11-05, [zKLctkg2_VY 00:03:05](https://youtu.be/zKLctkg2_VY?t=185))
- Stack funeral flowers on a floor; only works when the sneaking window is open so keep it open when AFK. (Pulse 2026-11-03, [wXzGcf67gmc 00:08:41](https://youtu.be/wXzGcf67gmc?t=521))
- Equip everybody with yellow belts for faster actions and thunder gloves for extra base find speed. (Pulse 2026-11-03, [wXzGcf67gmc 00:08:41](https://youtu.be/wXzGcf67gmc?t=521))
- Stack flowers to a big amount then use a designated breaker character once you hit a break point. (Pulse 2026-11-03, [wXzGcf67gmc 00:09:12](https://youtu.be/wXzGcf67gmc?t=552))
- On a new mastery bottom floor sit there for XP with black belts on all characters for about 100 extra levels each. (Pulse 2026-11-03, [wXzGcf67gmc 00:10:13](https://youtu.be/wXzGcf67gmc?t=613))
- Put rosary and silk veil on the breaker since different types multiply together; aim for under 100% (99% is enough). (Pulse 2026-11-03, [wXzGcf67gmc 00:09:12](https://youtu.be/wXzGcf67gmc?t=552))
- Funeral flowers: getting KO'd boosts stealth on that floor by 22% and resets when changing mastery; grievance garlands give extra flowers on KO. (Pulse 2026-11-03, [wXzGcf67gmc 00:08:10](https://youtu.be/wXzGcf67gmc?t=490))
- Taunting mark item increases the rate at which you get funeral flowers by some mechanism; he is not a sneaking guy. (Pulse 2026-11-03, [wXzGcf67gmc 00:10:43](https://youtu.be/wXzGcf67gmc?t=643))
- Omni Jade is weak but put one Centurion on it; Mastery Lute and Way of Haste are the only others to consider and Pip Squeak is bad. (Pulse 2026-10-31, [_wJJ9siUFLk 00:25:08](https://youtu.be/_wJJ9siUFLk?t=1508))
- Beastmaster kills have a 50% chance to cut incubator time by 3 seconds; it applies to everything in sneaking including shinies so Windwalker gives huge progress. (Pulse 2026-10-31, [_wJJ9siUFLk 00:03:03](https://youtu.be/_wJJ9siUFLk?t=183))
- He will drop another 10k hours into fractal to reach 40k hours for the sneaking buff. (Pulse 2026-10-31, [_wJJ9siUFLk 00:07:08](https://youtu.be/_wJJ9siUFLk?t=428))
- Compass upgrades can supply a multiplicative jade-gain bonus; his example reaches twice jade gain. (Griffy 2026-10-28, [C2oiRVIpmq8 00:27:10](https://youtu.be/C2oiRVIpmq8?t=1630))
- Moon of Sneak increases ninja-twin stealth but requires the next dust type. (Griffy 2026-10-28, [C2oiRVIpmq8 00:32:04](https://youtu.be/C2oiRVIpmq8?t=1924))
- Jade Emporium has a small 1.1x multi for Lumi gains. (Pulse 2026-10-23, [kbgSJRuGMRE 00:08:40](https://youtu.be/kbgSJRuGMRE?t=520))
- A new unannounced Jade Emporium purchase adds an extra mission and a 1.1x hard multiplier to Lumi gains; it was about 100k for him. (Pulse 2026-10-20, [QoNVVZXJwcg 00:07:06](https://youtu.be/QoNVVZXJwcg?t=426))
- Artifact chance doesn't work properly yet but will be good when fixed. (Pulse 2026-10-18, [d5rlLej6x8U 00:21:27](https://youtu.be/d5rlLej6x8U?t=1287))
- Even weak nunchucks are worth using to unlock more units when Double Bomb yields 28 damage per ten minutes with zero detection. (Griffy 2026-10-16, [yxgmoZQ59mY 01:10:04](https://youtu.be/yxgmoZQ59mY?t=4204))
- Always buy Sneaking upgrades with the discount active; he targets 2,000 on an unnamed upgrade. (Griffy 2026-10-16, [yxgmoZQ59mY 01:09:49](https://youtu.be/yxgmoZQ59mY?t=4189))
- Broken funeral flowers stop any ability to push sneaking into the deep end game where the meta revolves (Pulse 2026-10-16, [wL0qRyP7GGU 00:17:25](https://youtu.be/wL0qRyP7GGU?t=1045))
- Sneaking funeral flowers are broken and have halted people's sneaking progression (Pulse 2026-10-16, [wL0qRyP7GGU 00:16:54](https://youtu.be/wL0qRyP7GGU?t=1014))
- Comparing prices after switching characters demonstrates Wind Walker's discount; the shown price becomes 55,000. (Griffy 2026-10-16, [yxgmoZQ59mY 01:10:48](https://youtu.be/yxgmoZQ59mY?t=4248))
- His two rush victories provide additional Jade gain and damage. (Griffy 2026-10-16, [yxgmoZQ59mY 01:09:23](https://youtu.be/yxgmoZQ59mY?t=4163))
- Land rank database gives extra stealth for ninja twins, drop rate and damage; all stat is an automatic purchase, as are stalk values especially stalk value three. (Pulse 2026-10-14, [NlppEKJNCZM 00:21:22](https://youtu.be/NlppEKJNCZM?t=1282))
- Seek better nunchucks because the door needs eight hundred while current damage is around twelve per hour. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:31:11](https://youtu.be/N5yJ4-tZLbY?t=1871))
- With sufficient stealth balance upgrade costs around ten thousand while improving nunchuck finding and knockout chances. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:31:41](https://youtu.be/N5yJ4-tZLbY?t=1901))
- Allocate Price Recession before buying sneaking upgrades. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:09:03](https://youtu.be/N5yJ4-tZLbY?t=4143))
- Asteroid improves item finding but removes sneaking XP; it is strong later and poor for their current needs. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:31:11](https://youtu.be/N5yJ4-tZLbY?t=1871))
- Blue Belt grants sneaking XP and triples its effect when no other ninjas occupy the floor. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:31:11](https://youtu.be/N5yJ4-tZLbY?t=1871))
- Price Recession makes Ninja Knowledge upgrades cheaper per ten upgrades; the displayed reduction is 16.7 times. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:09:03](https://youtu.be/N5yJ4-tZLbY?t=4143))
- Sneaky Sneaky provides both additive and multiplicative sneaking XP for all ninjas. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:09:34](https://youtu.be/N5yJ4-tZLbY?t=4174))
- Generational Gemstones adds two sneaking gemstones and multiplies gemstone bonuses. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:09:34](https://youtu.be/N5yJ4-tZLbY?t=4174))
- World 4 Rift unlocks Sneaking Mastery and reaching the current top floor twelve enables further mastery bonuses. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:09:34](https://youtu.be/N5yJ4-tZLbY?t=4174))
- A detailed sneaking build is unnecessary this early. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:32:12](https://youtu.be/N5yJ4-tZLbY?t=1932))
- Gemstones are a later mastery reward and not yet relevant to this account. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:10:05](https://youtu.be/N5yJ4-tZLbY?t=4205))
- His bomb gives all ninjas on the same floor 23% stealth. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:31:11](https://youtu.be/N5yJ4-tZLbY?t=1871))
- He still needs a Kunai despite the displayed 30% item find chance. (Griffy 2026-09-27, [GgGwaPlW90M 00:10:45](https://youtu.be/GgGwaPlW90M?t=645))
- He declines full Sneaking auto trash. (Griffy 2026-09-27, [GgGwaPlW90M 00:12:25](https://youtu.be/GgGwaPlW90M?t=745))
- Gold charm talent is niche for sneaking; C tier since lots of points for something just okay. (Pulse 2026-09-25, [UrAwekQpjOE 00:29:19](https://youtu.be/UrAwekQpjOE?t=1759))
- Blessing luck talent is C tier like gold charms: not useless but many points for something just okay. (Pulse 2026-09-25, [UrAwekQpjOE 00:29:50](https://youtu.be/UrAwekQpjOE?t=1790))
- Both sneaking charm talents solid C. (Pulse 2026-09-25, [UrAwekQpjOE 00:42:15](https://youtu.be/UrAwekQpjOE?t=2535))
- Sneaking charms and blessing luck were C and are C. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:00](https://youtu.be/UrAwekQpjOE?t=2880))
- The Charms Got Rid: all gold charms give 2.25x higher bonuses; he levelled it a few days ago. (Pulse 2026-09-25, [UrAwekQpjOE 00:29:19](https://youtu.be/UrAwekQpjOE?t=1759))
- 6x better luck when using blessings in the sneaking inventory. (Pulse 2026-09-25, [UrAwekQpjOE 00:29:50](https://youtu.be/UrAwekQpjOE?t=1790))
- Other buffs include artifact find chance, sushi upgrades, new atom, stealth 3x, drop rate multi, cooking mastery, and plus five Royal Armory upgrades 50% cheaper (Pulse 2026-09-22, [s5M5dcdwXc4 00:02:35](https://youtu.be/s5M5dcdwXc4?t=155))
- Sneaking contains many valuable account-progression bonuses. (Griffy 2026-09-21, [KHuU392EW-4 00:24:53](https://youtu.be/KHuU392EW-4?t=1493))
- Removing stamp penalties improves printer samples. (Griffy 2026-09-21, [KHuU392EW-4 00:34:38](https://youtu.be/KHuU392EW-4?t=2078))
- Summoning rewards supply sneaking bonuses that help push sneaking quickly. (Griffy 2026-09-21, [KHuU392EW-4 00:24:23](https://youtu.be/KHuU392EW-4?t=1463))
- The purchased revive upgrade restores a knocked-out ninja once daily by moving it down and back up. (Griffy 2026-09-21, [KHuU392EW-4 00:33:04](https://youtu.be/KHuU392EW-4?t=1984))
- Level Exemption permanently removes underlevel stamp penalties; the shown chopping stamp rises from seventeen to sixty-five efficiency. (Griffy 2026-09-21, [KHuU392EW-4 00:34:38](https://youtu.be/KHuU392EW-4?t=2078))
- He also wants the laboratory-horizon extension even though the account cannot reach it yet. (Griffy 2026-09-21, [KHuU392EW-4 00:35:09](https://youtu.be/KHuU392EW-4?t=2109))
- Use the newly opened floor to find a kunai and free the next ninja; he has five hundred thousand jade coins. (Griffy 2026-09-21, [KHuU392EW-4 00:32:03](https://youtu.be/KHuU392EW-4?t=1923))
- Prioritize successful item finding and jade gain then useful sneaking bonuses while avoiding unnecessary spending. (Griffy 2026-09-21, [KHuU392EW-4 00:32:33](https://youtu.be/KHuU392EW-4?t=1953))
- Prioritize the fourth upgrade for action speed to perform actions and find items faster. (Griffy 2026-09-21, [KHuU392EW-4 00:33:35](https://youtu.be/KHuU392EW-4?t=2015))
- The newly available upgrades include increasing maximum charm levels. (Griffy 2026-09-21, [KHuU392EW-4 00:32:33](https://youtu.be/KHuU392EW-4?t=1953))
- Skilling and sneaking setup all four great: cheaper knowledge upgrades sneaking exp additive and multiplicative and gemstones necessary for progression (Pulse 2026-09-20, [DWEVaYI4iWA 00:46:35](https://youtu.be/DWEVaYI4iWA?t=2795))
- Moon of Sneak can probably get to about 500 or a bit higher. (Pulse 2026-09-13, [hM-HC11gshI 00:11:19](https://youtu.be/hM-HC11gshI?t=679))
- Focus on exalted stamps and nova farming; he is getting into trillions and reviewee can reach the low end. (Pulse 2026-09-13, [hM-HC11gshI 00:12:52](https://youtu.be/hM-HC11gshI?t=772))
- Go to world one gush on wind walker and farm nova dust actively on auto; do it now. (Pulse 2026-09-13, [hM-HC11gshI 00:11:19](https://youtu.be/hM-HC11gshI?t=679))
- Nova farming hurts RNG; finish an RNG break point first and then switch to wind walker. (Pulse 2026-09-13, [hM-HC11gshI 00:11:19](https://youtu.be/hM-HC11gshI?t=679))
- Mastery of destruction is crazy and roughly 100xed his damage; extra damage upgrade also good; rest are okay. (Pulse 2026-09-13, [hM-HC11gshI 00:12:21](https://youtu.be/hM-HC11gshI?t=741))
- Nova dust farming is 5 to 11x more efficient now but not worth it on a normal weekly grind unless insane. (Pulse 2026-09-13, [hM-HC11gshI 00:11:51](https://youtu.be/hM-HC11gshI?t=711))
- Nova upgrades give true multipliers including about 10 percent extra AFK gain and extra villager exp. (Pulse 2026-09-13, [hM-HC11gshI 00:11:51](https://youtu.be/hM-HC11gshI?t=711))
- A World 7 super talent (Wanames?) boosts these columns by a significant amount, so grab it to push land ranks higher. (Pulse 2026-09-06, [ccg4R9HlZzw 00:11:10](https://youtu.be/ccg4R9HlZzw?t=670))
- Emotion: chance for 1 million statues of statue EXP when zenith cluster forms; level statues while farming; went 700 to 755 in a week (Pulse 2026-08-29, [loL-bMjqkKY 00:15:50](https://youtu.be/loL-bMjqkKY?t=950))
- Smoke Devil gives 50x jade gain; 20x ninja stealth and 0.75 sneaky EXP. (Pulse 2026-08-29, [Pxeb4iWgXr4 00:07:37](https://youtu.be/Pxeb4iWgXr4?t=457))
- God ranks boost blessings if you have the Jade Emporium upgrade; check you have it. (Pulse 2026-08-28, [NMXC6aFcceM 00:23:58](https://youtu.be/NMXC6aFcceM?t=1438))
- Wind Walker provides sneaking bonuses including gemstone benefits. (Griffy 2026-08-03, [ypb7kpQov30 00:03:03](https://youtu.be/ypb7kpQov30?t=183))
- Smoke Devil grants one-hundred-times jade and forty-times ninja stealth plus a 2.5-times sneaking bonus. (Griffy 2026-07-19, [8C9vFwK6bUg 00:36:52](https://youtu.be/8C9vFwK6bUg?t=2212))
- Noble sluggo gives 1.5x artifact chance. (Will309 2026-06-24, [MQBw6P4Rozc 0:0](https://youtu.be/MQBw6P4Rozc?t=0))
- Find Jade Coins then upgrade Looting Ambition and obtain and equip nunchucks. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:39:41](https://youtu.be/ycZCe2N0Uzc?t=2381))
- Spend Jade on Way of Stealth and Looting Ambition while progressing toward nunchucks. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:40:41](https://youtu.be/ycZCe2N0Uzc?t=2441))
- Buy Looting Ambition and Nunchuck Grip then spend remaining Jade on reducing detection. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:41:43](https://youtu.be/ycZCe2N0Uzc?t=2503))
- Reduce detection and break doors to unlock more characters as the main early objective. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:42:44](https://youtu.be/ycZCe2N0Uzc?t=2564))
- Unequip nunchucks temporarily to generate Jade for the tutorial Emporium purchase. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:43:45](https://youtu.be/ycZCe2N0Uzc?t=2625))
- Buy Quick Ref to inspect sneaking and access Jade Emporium while doing other activities. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:44:15](https://youtu.be/ycZCe2N0Uzc?t=2655))
- Prioritize stealth to reduce detection with some optional item-drop investment. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:44:46](https://youtu.be/ycZCe2N0Uzc?t=2686))
- The next laboratory-extension purchase is not needed yet at this early stage. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:44:15](https://youtu.be/ycZCe2N0Uzc?t=2655))
- Save remaining Sands of Time for now. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:44:46](https://youtu.be/ycZCe2N0Uzc?t=2686))
- The timer underneath a character shows time until its next action. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:40:11](https://youtu.be/ycZCe2N0Uzc?t=2411))
- Equipment determines whether a character searches for items or breaks doors or unties captured characters. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:40:41](https://youtu.be/ycZCe2N0Uzc?t=2441))
- Sands of Time advances sneaking progress by six hours. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:41:13](https://youtu.be/ycZCe2N0Uzc?t=2473))
- Only the currently participating sneaking character receives levels at this initial stage. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:41:43](https://youtu.be/ycZCe2N0Uzc?t=2503))
- Nunchucks damage doors and the demonstrated pair deals twelve damage per action. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:42:13](https://youtu.be/ycZCe2N0Uzc?t=2533))
- Gloves increase action speed. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:42:13](https://youtu.be/ycZCe2N0Uzc?t=2533))
- Kunai release tied-up characters in the sneaking tower. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:42:13](https://youtu.be/ycZCe2N0Uzc?t=2533))
- Jade Emporium spends Jade Coins on permanent bonuses including Quick Ref and MSA Expander. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:43:14](https://youtu.be/ycZCe2N0Uzc?t=2594))
- Level Exemption removes penalties from underleveled skill stamps. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:43:14](https://youtu.be/ycZCe2N0Uzc?t=2594))
- Characters attacking doors do not generate Jade Coins. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:43:45](https://youtu.be/ycZCe2N0Uzc?t=2625))
- Each Emporium purchase unlocks another upgrade. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:44:15](https://youtu.be/ycZCe2N0Uzc?t=2655))
- Gemstones scale strongly and are an important progression target. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:53:04](https://youtu.be/kD7KZ5zX6Ss?t=3184))
- After Charmed I'm Sure use Brown Veil and Beads on most characters with double Lotus on two supports. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:52:04](https://youtu.be/kD7KZ5zX6Ss?t=3124))
- Use one Veil-and-Beads pusher with Yellow Belt and Lotus on everyone else. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:52:34](https://youtu.be/kD7KZ5zX6Ss?t=3154))
- Use Yellow Belt and Meteorite at lower difficulty to farm gemstones. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:53:04](https://youtu.be/kD7KZ5zX6Ss?t=3184))
- Veil and Beads combine multiplicatively. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:52:34](https://youtu.be/kD7KZ5zX6Ss?t=3154))
- Double-Lotus supports may be caught immediately but still provide stealth to the other characters. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:52:34](https://youtu.be/kD7KZ5zX6Ss?t=3154))
- Buy Science Junk in Jade Emporium. (Griffy 2026-02-21, [jvcxwsBebQI 00:09:13](https://youtu.be/jvcxwsBebQI?t=553))
- The Jade option multiplies Jade found by ninja twins. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:04:36](https://youtu.be/Ks4F_wrmVRA?t=276))
- Laboratory Bling in Jade Emporium unlocks three jewels through total lab thresholds ending at 2100. (Griffy 2026-01-29, [dliS5ZjijlA 00:55:46](https://youtu.be/dliS5ZjijlA?t=3346))
- Invest at least forty thousand hours toward the Nothing trophy for the sneaking bonus. (Griffy 2026-01-29, [dliS5ZjijlA 04:55:41](https://youtu.be/dliS5ZjijlA?t=17741))
- Use zero mastery when pursuing the level fifty yellow belt achievement. (Griffy 2026-01-29, [dliS5ZjijlA 08:46:44](https://youtu.be/dliS5ZjijlA?t=31604))
- Refinery is used more broadly than sneaking. (Griffy 2026-01-29, [Rr5KiEflTWE 00:11:43](https://youtu.be/Rr5KiEflTWE?t=703))
- Sneaking mastery bonuses keep sneaking useful after completing Jade Emporium upgrades. (Griffy 2026-01-29, [Rr5KiEflTWE 00:11:13](https://youtu.be/Rr5KiEflTWE?t=673))
- Sneaking ballot boosts stealth and XP for every ninja twin. (Griffy 2026-01-29, [Rr5KiEflTWE 00:10:41](https://youtu.be/Rr5KiEflTWE?t=641))
- The stated base sneaking bonus is 1.65 times XP and 65 percent stealth. (Griffy 2026-01-29, [Rr5KiEflTWE 00:11:13](https://youtu.be/Rr5KiEflTWE?t=673))
### 2025
- Super the ninja knowledge discount talent to support sneaking. (Griffy 2025-11-28, [fo2WwEKsty0 00:14:49](https://youtu.be/fo2WwEKsty0?t=889))
- Yellow 8 extended database gives +30 max level to the fifth column of the farming land rank database; strong for damage and drop rate and a must despite costing three. (Griffy 2025-11-10, [GIs09k2bhkY 00:04:39](https://youtu.be/GIs09k2bhkY?t=279))
- Green 2 gives 3x luck from blessings in sneaking inventory; symbols from green coral upgrade slots; situational as sneaking progress is stalling. (Griffy 2025-11-10, [GIs09k2bhkY 00:20:03](https://youtu.be/GIs09k2bhkY?t=1203))
- Green 1 gives gold charms in sneaking 1.5x bonus; good early for pushing masteries; late no since mastery 6 does not exist; situational. (Griffy 2025-11-10, [GIs09k2bhkY 00:19:32](https://youtu.be/GIs09k2bhkY?t=1172))
- Kunai no longer drop in sneaking if you have all 10 characters unlocked (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- You can hold down on ninja knowledge upgrades instead of clicking rapidly (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- You can click and hold reset spiral upgrades in Poppy (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Second fish about 900k POW adds ninja knowledge jade upgrade; symbols drop from any floor 2.72 more often (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Kunai stop dropping once every character is unlocked. (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Wind Walker greatly boosts your sneaking. (Griffy 2025-05-08, [bILOxu4ZSXo 00:04:01](https://youtu.be/bILOxu4ZSXo?t=241))
- Four pristine charms: cloud 1.15x drop rate and 1.3x bigger summoning winner bonus and sword 50% golden foods and stamp doubler 20% on loaded six and golden apple stamps (Nocturne 2025-04-27, [mpiBSlozwp0 00:26:42](https://youtu.be/mpiBSlozwp0?t=1602))
- Finishing sneaking mastery one (floor 12) unlocks a free 30% drop rarity bonus (Nocturne 2025-04-27, [mpiBSlozwp0 00:24:10](https://youtu.be/mpiBSlozwp0?t=1450))
- New fractal island bonus gives 2% sneaking per sneaking level; ranks name garbled. (Griffy 2025-02-04, [k7JuP6nt0JA 00:02:03](https://youtu.be/k7JuP6nt0JA?t=123))
- Jade gain % is bottom S or top A and fantastic; sneaking never ends so speeding it up is a big win. (Griffy 2025-01-02, [6Xx0tTVFLBE 00:19:25](https://youtu.be/6Xx0tTVFLBE?t=1165))
### 2024
- Two chips shown in rotation because of laboratory bling upgrade from sneaking (Griffy 2024-10-22, [_Uaktl6uOgk 00:02:01](https://youtu.be/_Uaktl6uOgk?t=121))
- Left side of rotation is without sneaking upgrade and right side is with laboratory bling sneaking upgrade; rotations differ by progress (Griffy 2024-10-22, [_Uaktl6uOgk 00:02:31](https://youtu.be/_Uaktl6uOgk?t=151))
- Bingo square: sneaking Mastery 2. (Griffy 2024-10-17, [x4_MMA9sNO4 00:00:31](https://youtu.be/x4_MMA9sNO4?t=31))
- Bingo square: sneaking Mastery 2 floor four. (Griffy 2024-10-17, [x4_MMA9sNO4 00:02:02](https://youtu.be/x4_MMA9sNO4?t=122))
- World 6 Jade Emporium scientific pencil (name garbled) gives money percent from crops discovered. (Griffy 2024-09-07, [A3uRaOEOENU 00:05:05](https://youtu.be/A3uRaOEOENU?t=305))
- Last priority is farming experience, but don't ignore it: farming level gives stealth and meal bonuses. (Nocturne 2024-07-25, [MgLk7zP1vh8 00:16:20](https://youtu.be/MgLk7zP1vh8?t=980))
- Seed of stealth, first account bonus, gives 2% more stealth per farming level (58% for him) for all ninjas; great for sneaking masteries. (Nocturne 2024-07-25, [MgLk7zP1vh8 00:05:09](https://youtu.be/MgLk7zP1vh8?t=309))
- Rank 6 increases stealth of Ninja Twins by 2% (Griffy 2024-07-09, [rkPc9RQeCTc 00:01:32](https://youtu.be/rkPc9RQeCTc?t=92))
- Pristine charms give a random permanent charm with no duplicates; two per week for 1840 gems (Griffy 2024-04-27, [25bteJumfjg 00:28:43](https://youtu.be/25bteJumfjg?t=1723))
- Mainframe jewels give a random jewel you own with no duplicates; two weekly for 900 gems (Griffy 2024-04-27, [25bteJumfjg 00:22:31](https://youtu.be/25bteJumfjg?t=1351))
- Ionized sigils give third sigil upgrade; if golden sigils unlocked preemptively level chosen sigils so ionized upgrades are ready (Nocturne 2024-04-13, [HxHr785Sw2E 00:27:46](https://youtu.be/HxHr785Sw2E?t=1666))
- Golden items give bonuses while in inventory; get one of each as soon as you can (Nocturne 2024-04-13, [HxHr785Sw2E 00:04:06](https://youtu.be/HxHr785Sw2E?t=246))
- Priority is stealth first then equipment upgrades (Nocturne 2024-04-13, [HxHr785Sw2E 00:06:12](https://youtu.be/HxHr785Sw2E?t=372))
- Upgrade currency conduit next but level the alchemy bubble that reduces its cost first before dumping jade (Nocturne 2024-04-13, [HxHr785Sw2E 00:06:12](https://youtu.be/HxHr785Sw2E?t=372))
- Way of haste is equal priority to stealth; raises action speed giving more jade exp and items and faster door breaking (Nocturne 2024-04-13, [HxHr785Sw2E 00:06:42](https://youtu.be/HxHr785Sw2E?t=402))
- Next tier: sneaking exp and looting ambition as equal priority; exp bonuses are good (Nocturne 2024-04-13, [HxHr785Sw2E 00:07:12](https://youtu.be/HxHr785Sw2E?t=432))
- Scroll of power (floor 4) gives sneaking exp jade coins and total stealth; recommended on an archer character for future elite class bonus (Nocturne 2024-04-13, [HxHr785Sw2E 00:15:28](https://youtu.be/HxHr785Sw2E?t=928))
- Taunting mark takes knockouts instead of other characters; stack with ninja log to reduce knockouts (Nocturne 2024-04-13, [HxHr785Sw2E 00:16:31](https://youtu.be/HxHr785Sw2E?t=991))
- Level characters as much as possible since sneaking level is the base for all multipliers; displayed numbers match real gains (Nocturne 2024-04-13, [HxHr785Sw2E 00:22:42](https://youtu.be/HxHr785Sw2E?t=1362))
- Periodically return to low floors for items as charms level up since bonuses are worth it (Nocturne 2024-04-13, [HxHr785Sw2E 00:23:13](https://youtu.be/HxHr785Sw2E?t=1393))
- Leave sneaking menu open via quick reference map while AFKing for noticeably more items (Nocturne 2024-04-13, [HxHr785Sw2E 00:23:44](https://youtu.be/HxHr785Sw2E?t=1424))
- Break a door or untie if under 24 hours (he used under 12 with one character); higher tiers justify 2-3 characters (Nocturne 2024-04-13, [HxHr785Sw2E 00:23:44](https://youtu.be/HxHr785Sw2E?t=1424))
- No meal left behind gives extra level on all plates without spending ladles; he considered it a big deal (Nocturne 2024-04-13, [HxHr785Sw2E 00:25:45](https://youtu.be/HxHr785Sw2E?t=1545))
- Charmed I'm sure is one of the biggest bonuses to get ASAP; lets you equip two of the same item like two lotuses (Nocturne 2024-04-13, [HxHr785Sw2E 00:26:45](https://youtu.be/HxHr785Sw2E?t=1605))
- Level three vials: green leaf tea (untie rate) refreshment (sneaking exp) royal cola (jade coins) (Nocturne 2024-04-13, [HxHr785Sw2E 00:30:49](https://youtu.be/HxHr785Sw2E?t=1849))
- Keep trash bad items off until your inventory starts filling up (Nocturne 2024-04-13, [HxHr785Sw2E 00:09:18](https://youtu.be/HxHr785Sw2E?t=558))
- Clicking with trash lit up deletes items permanently so be careful (Nocturne 2024-04-13, [HxHr785Sw2E 00:09:48](https://youtu.be/HxHr785Sw2E?t=588))
- Ninja looter is a large bubble; if you don't have the cheep pet you must equip it for it to be active (Nocturne 2024-04-13, [HxHr785Sw2E 00:30:18](https://youtu.be/HxHr785Sw2E?t=1818))
- Boxing gloves only unlock from floor 8 so don't spend jade leveling them until floor 8 (Nocturne 2024-04-13, [HxHr785Sw2E 00:05:41](https://youtu.be/HxHr785Sw2E?t=341))
- Keep adding lotus and smoke bombs as long as two to three characters farm jade (Nocturne 2024-04-13, [HxHr785Sw2E 00:22:12](https://youtu.be/HxHr785Sw2E?t=1332))
- Higher tier nunchuck does 15 billion versus 1.1 billion for base wood at same level (Nocturne 2024-04-13, [HxHr785Sw2E 00:11:22](https://youtu.be/HxHr785Sw2E?t=682))
- Loadout options: per hour display and hide loot tables; he recommends keeping loot table question marks displayed (Nocturne 2024-04-13, [HxHr785Sw2E 00:08:16](https://youtu.be/HxHr785Sw2E?t=496))
- Ideal setup: start with three lotus characters and add more; put all 10 characters on the same floor (Nocturne 2024-04-13, [HxHr785Sw2E 00:19:41](https://youtu.be/HxHr785Sw2E?t=1181))
- Balance lotus count for best total jade per hour; he found three lotus characters beat seven for his account (Nocturne 2024-04-13, [HxHr785Sw2E 00:21:12](https://youtu.be/HxHr785Sw2E?t=1272))
- Lotus flower is like smoke bomb with more stealth per level: smoke bomb 65 gives 241 lotus 66 gives 423 (Nocturne 2024-04-13, [HxHr785Sw2E 00:17:37](https://youtu.be/HxHr785Sw2E?t=1057))
- Charms are important up to about level 75-80; beyond that gains are around 1% with floors 1-12 unlocked (Nocturne 2024-04-13, [HxHr785Sw2E 00:05:08](https://youtu.be/HxHr785Sw2E?t=308))
- Use meteorite when farming items on earlier floors to boost item find and spend less time there (Nocturne 2024-04-13, [HxHr785Sw2E 00:14:27](https://youtu.be/HxHr785Sw2E?t=867))
- Floor 11 to 12 gives about 20x more jade; unlock doors sooner but don't spend 2-3 days on one (Nocturne 2024-04-13, [HxHr785Sw2E 00:24:45](https://youtu.be/HxHr785Sw2E?t=1485))
- Later Emporium bonuses include giant bean stalk new lab jewels new artifacts and ionized sigils (Nocturne 2024-04-13, [HxHr785Sw2E 00:01:02](https://youtu.be/HxHr785Sw2E?t=62))
- Sovereign artifacts add tier past eldritch in sailing; also turtle critter for trapping; three Edge Island artifacts and three lab jewels (Nocturne 2024-04-13, [HxHr785Sw2E 00:27:15](https://youtu.be/HxHr785Sw2E?t=1635))
- Sovereign artifacts give extra tier past eldritch for each bonus (Nocturne 2024-04-13, [HxHr785Sw2E 00:31:51](https://youtu.be/HxHr785Sw2E?t=1911))
- Sneaking unlocks in world 6; tower has floors and ninja knowledge tab (jade upgrades) and loadout tab (items per character) (Nocturne 2024-04-13, [HxHr785Sw2E 00:00:00](https://youtu.be/HxHr785Sw2E?t=0))
- Jade Emporium is the reward section: collect jade from the tower and spend it on bonuses elsewhere in the game (Nocturne 2024-04-13, [HxHr785Sw2E 00:00:30](https://youtu.be/HxHr785Sw2E?t=30))
- Character progress bar shows exp per hour jade per hour and detection chance; rewards arrive when the timer completes (Nocturne 2024-04-13, [HxHr785Sw2E 00:01:33](https://youtu.be/HxHr785Sw2E?t=93))
- Floor 3 drops three accessories plus a kunai; kunai must be equipped to untie new characters (Nocturne 2024-04-13, [HxHr785Sw2E 00:03:05](https://youtu.be/HxHr785Sw2E?t=185))
- Untied characters start at level 1 on the floor they were untied and need leveling and equipment (Nocturne 2024-04-13, [HxHr785Sw2E 00:03:35](https://youtu.be/HxHr785Sw2E?t=215))
- Ninja knowledge tab spends jade on stats and max item levels (Nocturne 2024-04-13, [HxHr785Sw2E 00:04:06](https://youtu.be/HxHr785Sw2E?t=246))
- Each character equips one weapon and two accessories; hats are cosmetic (Nocturne 2024-04-13, [HxHr785Sw2E 00:09:48](https://youtu.be/HxHr785Sw2E?t=588))
- Nunchuck damage scales hugely about every 10 levels: level 71 deals 24.2M and level 86 deals 328M (Nocturne 2024-04-13, [HxHr785Sw2E 00:10:19](https://youtu.be/HxHr785Sw2E?t=619))
- Level 96 wooden nunchuck deals 1.1 billion; higher level breaks doors faster and better tiers come later (Nocturne 2024-04-13, [HxHr785Sw2E 00:10:51](https://youtu.be/HxHr785Sw2E?t=651))
- Kunai only untie characters; higher level and tier raise untie rate (Nocturne 2024-04-13, [HxHr785Sw2E 00:11:22](https://youtu.be/HxHr785Sw2E?t=682))
- Silk veil multiplies total stealth (Nocturne 2024-04-13, [HxHr785Sw2E 00:16:00](https://youtu.be/HxHr785Sw2E?t=960))
- Shiny smoke gives jade coins and doubles at zero detection; can be used on several characters on one floor unlike jade belts (Nocturne 2024-04-13, [HxHr785Sw2E 00:17:05](https://youtu.be/HxHr785Sw2E?t=1025))
- Rosaries multiply total stealth and multiply together with silk veil (Nocturne 2024-04-13, [HxHr785Sw2E 00:18:09](https://youtu.be/HxHr785Sw2E?t=1089))
- Example: adding silk veil 7x to rosary character took total stealth from about 11.9 million to 172 million (Nocturne 2024-04-13, [HxHr785Sw2E 00:18:39](https://youtu.be/HxHr785Sw2E?t=1119))
- Lotus characters sit at 100% detection while silk veil and rosary characters hit 9%; two more lotus drops them to 5% (Nocturne 2024-04-13, [HxHr785Sw2E 00:20:12](https://youtu.be/HxHr785Sw2E?t=1212))
- Sneaky peaky stamp gives sneaking exp; jade mint stamp gives jade coin and is a rare rice cake drop in world 6 (Nocturne 2024-04-13, [HxHr785Sw2E 00:28:17](https://youtu.be/HxHr785Sw2E?t=1697))
- Three star signs help: ninja twin stealth sneaking exp and 10% multiplicative jade gain (Nocturne 2024-04-13, [HxHr785Sw2E 00:28:47](https://youtu.be/HxHr785Sw2E?t=1727))
- Last sigil gives 50% jade coins listed but with sailing and other multipliers is about 250-300%; level to gold tier (Nocturne 2024-04-13, [HxHr785Sw2E 00:30:49](https://youtu.be/HxHr785Sw2E?t=1849))
- Slab gives jade gain depending on jade magnetism from the Emporium (Nocturne 2024-04-13, [HxHr785Sw2E 00:31:51](https://youtu.be/HxHr785Sw2E?t=1911))
- Summoning gives 25x jade gain and 8x sneaking exp plus hidden winds lantern multiplier; max the summoner table (Nocturne 2024-04-13, [HxHr785Sw2E 00:32:23](https://youtu.be/HxHr785Sw2E?t=1943))
- Trash bad items auto-deletes items 10 or 20 levels below best; useful once at level 50-60+ with lots of item find (Nocturne 2024-04-13, [HxHr785Sw2E 00:08:46](https://youtu.be/HxHr785Sw2E?t=526))
- At 18 QQQ more jade you can unlock cosmetic ninja hats in the world (Nocturne 2024-04-13, [HxHr785Sw2E 00:28:17](https://youtu.be/HxHr785Sw2E?t=1697))
- He used a level 54 kunai to untie his last character; above about 60 isn't really necessary (Nocturne 2024-04-13, [HxHr785Sw2E 00:11:54](https://youtu.be/HxHr785Sw2E?t=714))
- Ender Captain is a new captain type unlockable (Nocturne 2024-04-13, [HxHr785Sw2E 00:27:46](https://youtu.be/HxHr785Sw2E?t=1666))
- Crop depot gives additional 1.4 thousand per jade gain at all 120 crops unlocked (Nocturne 2024-04-13, [HxHr785Sw2E 00:32:54](https://youtu.be/HxHr785Sw2E?t=1974))
- Ninja knowledge upgrades can shorten the progress timer; dragging kunai or nunchuk onto a character's door shows damage dealt (Nocturne 2024-04-13, [HxHr785Sw2E 00:02:04](https://youtu.be/HxHr785Sw2E?t=124))
- Gloves drop from floor 8+ in three tiers (chain mail Thunder) and increase jade and item find (Nocturne 2024-04-13, [HxHr785Sw2E 00:11:54](https://youtu.be/HxHr785Sw2E?t=714))
- Total stealth is seen in the skills menu sneaking tab; more base stealth makes total stealth items better (Nocturne 2024-04-13, [HxHr785Sw2E 00:16:00](https://youtu.be/HxHr785Sw2E?t=960))
- Green belt increases jade coins like goodie bag but its bonus multiplies with belt bonus (Nocturne 2024-04-13, [HxHr785Sw2E 00:16:00](https://youtu.be/HxHr785Sw2E?t=960))
- Emporium MSA expanders boost MSA totalizer and town level exemption removes the underleveled penalty for stamps (Nocturne 2024-04-13, [HxHr785Sw2E 00:25:15](https://youtu.be/HxHr785Sw2E?t=1515))
- Emporium has three new laboratory bonuses depending on character movement (Nocturne 2024-04-13, [HxHr785Sw2E 00:25:15](https://youtu.be/HxHr785Sw2E?t=1515))
- Crop depot scientist gives about seven crop depot bonuses based on crops unlocked (Nocturne 2024-04-13, [HxHr785Sw2E 00:25:45](https://youtu.be/HxHr785Sw2E?t=1545))
- Confetti and jade magnetism give bonuses based on slab (Nocturne 2024-04-13, [HxHr785Sw2E 00:25:45](https://youtu.be/HxHr785Sw2E?t=1545))
- Revenge of the pickle gives more boss kills in death note by bonjo pickles in inventory but too many cause a damage penalty (Nocturne 2024-04-13, [HxHr785Sw2E 00:26:15](https://youtu.be/HxHr785Sw2E?t=1575))
- Plus one meal every day is pretty awesome (Nocturne 2024-04-13, [HxHr785Sw2E 00:26:15](https://youtu.be/HxHr785Sw2E?t=1575))
- Serif cosmos gives extra 10% to star signs per 20 summoning levels so keep leveling summoning (Nocturne 2024-04-13, [HxHr785Sw2E 00:29:18](https://youtu.be/HxHr785Sw2E?t=1758))
- Crystal candlelite gives stealth leak spirit gives jade coins baby troll gives sneaking exp all passive so collect them (Nocturne 2024-04-13, [HxHr785Sw2E 00:29:18](https://youtu.be/HxHr785Sw2E?t=1758))
- World 2 bubbles: stealth chapter (stealth) hinge buster (door damage) ninja looter (item find) and lowcost bubble (cheaper currency conduit) (Nocturne 2024-04-13, [HxHr785Sw2E 00:29:48](https://youtu.be/HxHr785Sw2E?t=1788))
- Emporium unlocks 100% extra jade from MSA totalizer depending on waves cleared in world 3 (Nocturne 2024-04-13, [HxHr785Sw2E 00:31:19](https://youtu.be/HxHr785Sw2E?t=1879))
- Frazzleberry gives more sneaking exp from the dinner menu (Nocturne 2024-04-13, [HxHr785Sw2E 00:31:19](https://youtu.be/HxHr785Sw2E?t=1879))
- Mr loin steak gives 420% jade coin gain at his level 70 dinner plate (Nocturne 2024-04-13, [HxHr785Sw2E 00:31:19](https://youtu.be/HxHr785Sw2E?t=1879))
- Winds lantern increases winner bonuses from summoning wins which help sneaking (Nocturne 2024-04-13, [HxHr785Sw2E 00:32:23](https://youtu.be/HxHr785Sw2E?t=1943))
- Everything needs upgrading by jade available; early priority is a little stealth then best nunchucks and kunai to break doors and unlock characters (Nocturne 2024-04-13, [HxHr785Sw2E 00:04:37](https://youtu.be/HxHr785Sw2E?t=277))
- Move characters up a floor once detection is below about 50-55% for more exp and jade per hour (Nocturne 2024-04-13, [HxHr785Sw2E 00:22:12](https://youtu.be/HxHr785Sw2E?t=1332))
- Majang? boosters next to raise door damage and untie rate; spend a few points to cut untie time (Nocturne 2024-04-13, [HxHr785Sw2E 00:07:12](https://youtu.be/HxHr785Sw2E?t=432))
- Smoke bombs become necessary on floors 7-9 for enough stealth; initially about 50% bonus; equip on one char to buff others (Nocturne 2024-04-13, [HxHr785Sw2E 00:13:26](https://youtu.be/HxHr785Sw2E?t=806))
- Floor 1 loot has three cosmetic hats a nunchuck needed to break the first door and two accessories (Nocturne 2024-04-13, [HxHr785Sw2E 00:02:35](https://youtu.be/HxHr785Sw2E?t=155))
- Smoke bomb gives stealth bonus to every other ninja on the floor and is one of the best early items (Nocturne 2024-04-13, [HxHr785Sw2E 00:12:56](https://youtu.be/HxHr785Sw2E?t=776))
- Ninja log gives chance not to be knocked out when detected; smoke bomb plus log carry you through first 2-3 floors (Nocturne 2024-04-13, [HxHr785Sw2E 00:13:57](https://youtu.be/HxHr785Sw2E?t=837))
- Floor 2 drops goodie bag for more jade coins that scales well and a meteorite for item find with no sneaking exp (Nocturne 2024-04-13, [HxHr785Sw2E 00:14:27](https://youtu.be/HxHr785Sw2E?t=867))
- Blue belt gives sneaking exp; all belt bonuses are tripled if the ninja is alone on a floor so use to level new characters (Nocturne 2024-04-13, [HxHr785Sw2E 00:14:57](https://youtu.be/HxHr785Sw2E?t=897))
- Early charms are smoke bomb and ninja log; floor 2 adds jade pouch first belt and meteor rock (Nocturne 2024-04-13, [HxHr785Sw2E 00:12:24](https://youtu.be/HxHr785Sw2E?t=744))
- Main farming rewards come from crop depot; rewards depend on Jade Emporium unlocks and are multiplied by number of crops unlocked. (Nocturne 2024-03-29, [kO0SEfN7fRY 00:01:02](https://youtu.be/kO0SEfN7fRY?t=62))
- Crop depot bonuses from Jade Emporium include a large character damage multiplier. (Nocturne 2024-03-29, [kO0SEfN7fRY 00:01:34](https://youtu.be/kO0SEfN7fRY?t=94))
- Crop depot gives more jade gain which helps progress Jade Emporium via sneaking. (Nocturne 2024-03-29, [kO0SEfN7fRY 00:01:34](https://youtu.be/kO0SEfN7fRY?t=94))
- Jade Emporium has farming-related bonuses like MSA expander for farming EXP and crop depot scientist unlocking depot bonuses. (Nocturne 2024-03-29, [kO0SEfN7fRY 00:33:26](https://youtu.be/kO0SEfN7fRY?t=2006))
- Science pin helps gaming chance and science paintbrush gives more critters per trap (not yet unlocked). (Nocturne 2024-03-29, [kO0SEfN7fRY 00:33:26](https://youtu.be/kO0SEfN7fRY?t=2006))
- At least 15 other Jade Emporium upgrades are not yet unlocked. (Nocturne 2024-03-29, [kO0SEfN7fRY 00:33:59](https://youtu.be/kO0SEfN7fRY?t=2039))
- MSA totalizer gives chance for more farming EXP based on totems; bonus comes from Jade Emporium. (Nocturne 2024-03-29, [kO0SEfN7fRY 00:30:23](https://youtu.be/kO0SEfN7fRY?t=1823))
- Sneaking charm Gumstick obtained at very low chance gives 50% golden food effect. (Griffy 2024-03-08, [pQYFdshhF5M 00:06:08](https://youtu.be/pQYFdshhF5M?t=368))
- Jade Emporium unlocks the Bean Stock structure for jade coins from sneaking; dropping a 10K stack of a golden food makes it account bound for every character. (Griffy 2024-03-08, [pQYFdshhF5M 00:04:37](https://youtu.be/pQYFdshhF5M?t=277))
- You can buy Bean Stock upgrades to drop 100K of a golden food for even more bonuses; very strong mechanic. (Griffy 2024-03-08, [pQYFdshhF5M 00:04:37](https://youtu.be/pQYFdshhF5M?t=277))
- Must drop 10K first then 100K per unique golden food; cannot skip tier; 110K per food is the cap; one and done. (Griffy 2024-03-08, [pQYFdshhF5M 00:04:37](https://youtu.be/pQYFdshhF5M?t=277))
- Cannot double dip with upgrades but can have the 100K bonus and still equip golden food on your character: free stats. (Griffy 2024-03-08, [pQYFdshhF5M 00:04:37](https://youtu.be/pQYFdshhF5M?t=277))
- The more expensive super sized golden bean stacking upgrade allows depositing another 100000 for 110000 total pieces per golden food. (Nocturne 2024-03-02, [2sZ62Yvmod4 00:01:32](https://youtu.be/2sZ62Yvmod4?t=92))
- The beanstalk is unlocked through the Jade Emporium with the sneaking skill and has two upgrades. (Nocturne 2024-03-02, [2sZ62Yvmod4 00:01:32](https://youtu.be/2sZ62Yvmod4?t=92))
- The first upgrade (golden food beanstalk) lets you deposit 10000 of a specific golden food to permanently gain its bonus. (Nocturne 2024-03-02, [2sZ62Yvmod4 00:01:32](https://youtu.be/2sZ62Yvmod4?t=92))
- Buy the upgrade looting ambition on the left under the Jade coin amount to unlock drops while sneaking. (Griffy 2024-02-18, [O5XtGRiv6g4 00:01:32](https://youtu.be/O5XtGRiv6g4?t=92))
- Next quest requires buying from the Jade Emporium left of the tower; it sells permanent bonuses using the same currency as the tower. (Griffy 2024-02-18, [O5XtGRiv6g4 00:02:33](https://youtu.be/O5XtGRiv6g4?t=153))
- First sneaking quest requires finding 100 Jade coins; pick up coins and hover on the floor to see Jade and XP rate. (Griffy 2024-02-18, [O5XtGRiv6g4 00:01:01](https://youtu.be/O5XtGRiv6g4?t=61))
- Next quest step is to obtain chain nunchucks. (Griffy 2024-02-18, [O5XtGRiv6g4 00:01:32](https://youtu.be/O5XtGRiv6g4?t=92))
- Nunchucks are for pushing to a new floor and attack doors; if no door they default to search mode. (Griffy 2024-02-18, [O5XtGRiv6g4 00:02:03](https://youtu.be/O5XtGRiv6g4?t=123))
- Equipped weapons act like modes; with no weapon equipped is searching mode which gets Jade coins (Griffy 2024-02-18, [O5XtGRiv6g4 00:01:32](https://youtu.be/O5XtGRiv6g4?t=92))
- When breaking doors you receive no XP (Griffy 2024-02-18, [O5XtGRiv6g4 00:02:03](https://youtu.be/O5XtGRiv6g4?t=123))
- Second floor has a tied-up friend; untie by equipping a kunai found by searching same floor; untying gives no XP (Griffy 2024-02-18, [O5XtGRiv6g4 00:02:03](https://youtu.be/O5XtGRiv6g4?t=123))
- Recap: no weapon is searching mode (Griffy 2024-02-18, [O5XtGRiv6g4 00:02:03](https://youtu.be/O5XtGRiv6g4?t=123))
### 2023
- Siege Breaker is the only class that can get bugs at a decent rate (Griffy 2023-12-19, [XZWmzWC1_W4 00:03:03](https://youtu.be/XZWmzWC1_W4?t=183))
<!-- CLAIMS:END -->
