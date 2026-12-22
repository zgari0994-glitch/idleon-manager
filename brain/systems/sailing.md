---
name: sailing
description: "W5 Sailing: how it works, stages, tricks, skips, links, patches, then every creator claim"
world: W5
guide_written: 2026-12-21
---
# Sailing

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-5/sailing (guide L121)
- AutoReview: Sailing
- Planner: model/sailing.py
- Creator rows: 432
- Findings: sailing_plan
- Checklist: [[sailing]]: captains reviewed, when to trade, how to get a ship to 300 for the buff, right boats/captains/islands
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Boats to level 400, then 600 (Zack 2026-12-16); artifact find alongside with the second-best boat"
coverage: partial   # audit 2026-11-28: r1-r3 artifact find priority Pulse + Griffy; which artifacts = AutoReview
ladder:
  - {tier: 1, target: "Find the 4 missing: Fang of the Gods, Nomenclature, Me First Dollar, Bloodclot", source: "AutoReview", date: "2026-11-27"}
  - {tier: 2, target: "18 artifacts at tier 4 -> 5 (Gummy Orb, Fury Relic, Weatherbook, Crystal Steak...)", source: "AutoReview", date: "2026-11-27"}
  - {tier: 3, target: "tier 5 -> 6 (11 at 5, 8 at 6)", source: "AutoReview", date: "2026-11-27"}
objective: {rung: 1, now: "37/41 found", target: "41/41", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "captain shop vs Griffy advice, trades, boat upgrades, boat->island sends"}
buffs:
  - {source: "x1 artifact find levers (card ranks them); summoning Teal: Monty 1.59x, Jojo 1.7x, Mr. K 1.81x artifact find", world: 6, owned: false, now: null, next: null, owner: "Autistocat"}
triggers:
  - {when: "Teal summoning artifact-find battles won", then: "re-run odds; recheck which missing artifact is reachable"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Daily captain shop/trades/boat upgrades per the card", stat: "artifact find", gain_pct: null, unblocks: [], source: "Griffy + Toolbox", active_min: 5, wait_hr: null, cost: null, urgent: false}
# audit 2026-11-28: r1 Missing 4 artifacts: no creator claim on Fang of the Gods / Nomenclature / Me First Dollar / Bloodclot by name. Pulse 2026-09-02 oRTdKQdYJv0 00:17:20 (The More G7: +1.3x artifact find, first of four points S). Order = AutoReview.
# audit 2026-11-28: r2-r3 artifact tiers 4 -> 5 -> 6: Griffy 2026-09-21 KHuU392EW-4 01:08:20 (prioritize sailing speed + artifact chance); Griffy 2026-02-21 jvcxwsBebQI 00:01:31 (Research unlocks Transcendent tier). Per-artifact order = my read.
# GAP: no creator order for the 4 missing artifacts
```
<!-- GOAL:END -->

<!-- GUIDE (Claude, T271 2026-12-21: read this part; claims are at the bottom) -->
## Zack's corrections (beat creators and math)
- 2026-12-16: the goal is boats to level 400, then 600. Replaced the 2026-11-26 note "400 out of reach for now" (moved to History).
- 2026-12-08: never reject a shop captain for being low level; always name which captain to fire. Captains are letters, boats are 1-20.
- 2026-11-30: Siege Breaker on the skilling preset before gathering treasure.

## Goal
- Target: all 20 boats at 400. Now, gap and next boat: live from `model/sailing_review.py` (save 20261221T0025: 2 of 20, Boat 3 next at 357).

## How it works (mechanics, multipliers, formulas; cite source)
- A boat's level = loot levels + speed levels. Each boat pays with its own currencies: loot on Boats 1-4 costs gold, every other upgrade costs one island's loot (Toolbox sailing.ts).
- Level 400 = 3x treasure, 3x speed, 3x artifact chance. Only once Research "Revival of the Undead Battalion" is bought (Pulse 2026-09-02 oRTdKQdYJv0 00:16:49; owned on this account).
- Trips can't go under a minimum time (31 min now). A boat already at that floor gains nothing from more speed at that island (Toolbox).
- Artifact odds depend on the island and are very uneven, so where the artifact boat sits matters more than its level (Toolbox thresholds: Rocky Peaks 220M vs The Maw 2.25B).
- Trader (game code N.js, read 2026-12-21): the item is picked from the 6-hour clock (1 AM, 7 AM, 1 PM, 7 PM ET in winter) at the moment you load into a map, then stays until you load another. Price = 20% of that stack at load, payout fixed too. No limit per window: each click trades again while the stack covers the price, so 5 clicks empty it. Seen live: Zack still had the 7 AM item at 7:04 PM because he hadn't changed maps.
- Trader payout per loot climbs 1.6x per island, so stock from late islands (The Edge) is worth by far the most gold (Toolbox getMoneyValue, same formula in N.js).

## What matters at each stage
- Early: equal boats and captains, unlock slots first (Griffy 2026-01-08 Rh_Oj08oB8A 00:11).
- Before all artifacts: artifact chance. After: sailing speed (Griffy 2026-01-29 Rr5KiEflTWE 00:15).
- Here now (Late W7): get boats over the 400 line one at a time, best artifact island for the second-best boat. Order = computed. My read, built on Pulse's 400 claim.
- Next: 600 boats, "a big deal" for artifact find (Pulse 2026-10-23 kbgSJRuGMRE 00:22). Needs a Menagerie unlock too (Toolbox).

## Tricks
- Trade spare loot for gold bars to level boats (Griffy 2026-09-21 KHuU392EW-4 00:15:34). Wrong when: the next boat needs that same loot.
- Minimum chest as low as you can without the pile filling between visits (Nocturne 2023-02-17 hcx5Dkb751E 00:04:10; old, but corgan's simulator agrees on this save).
- Two-hour claims for key artifacts (Pulse 2026-09-23 sVgWWP15yak 00:00). Siege Breaker with boats waiting in harbor doubles artifact tries (Pulse 2026-10-31 _wJJ9siUFLk 00:26). Active play only.
- Black Star on artifact find: 130 to 300 in one click for Pulse (2026-10-31 _wJJ9siUFLk 00:28). Check [[palette]] first, it's a shared resource.

## What to skip
- Re-sorting all 20 boats for treasure: the two level 400 boats make about 97% of it (corgan, this save).
- Cheapest-first upgrades: they eat trade stock and the next boat's loot (my read, computed).
- Miracle Chests and Bottled Wind with real money (Griffy 2026-01-08 Rh_Oj08oB8A 00:15).

## Links
- Feeds -> [[divinity]] (gold for blessings and R6 god rank, Ashen Urn), [[talents]] (Fury Relic levels), [[library]]
- Fed by <- [[slab]] (10 AD Tablet speed), [[research]] (400 bonus, Transcendent tier), [[summoning]] (artifact find wins), [[menagerie]] (600 boats, tier 7), [[palette]]
- Uses (reserve-checked) : gold bars, shared with [[divinity]] blessings
- Unlocks / is gated by : Research grid 105 for 400, Menagerie for 600

## Patch changes
- 2026-10-16: captain loot bonus became its own multiplier; tier 7 artifacts and a new boat type added (Pulse NEQ-qRLEfC4). Tier 7 had a bug giving 1x (Pulse wL0qRyP7GGU 00:20); no claim says it's fixed, so check before taking one to 7.

## Plan
- Live decision: `brain/review.yaml` (Sailing), on Ticles' card.

## Today (written by the decision layer each pull)

## History and lessons (moved from Project memory 2026-11-21; dated state is history, live data wins)
- 2026-11-26 to 2026-12-16: "boat 400 out of reach, push artifact find" was the call. Retired by Zack 2026-12-16; at the time 1 boat was at 300, now 2 are at 400.
- Autisticles card: read boat/captain assignments, confirm vs artifact targets, say only what changes; captain swaps from verified info only (Toolbox formulas). Goal: artifacts only, as efficiently as possible; accepts short slowdowns (new captain from 1) if better overall.

<!-- STAGES:START -->
```yaml
# T257 queue 96 stages block. Stage tag per row = my read (no creator named stages; AutoReview rates Sailing Late W7, tier 18, next Practical Max); rows from the approved GOAL ladder above
# Save 20261220T1548: 40 of 41 artifacts found (Bloodclot 0); tiers 17 at 4, 15 at 5, 8 at 6, 0 at 7; Fang of the Gods / Nomenclature / Me First Dollar found at 4; boat A artifact find 1,843% before captain; transcendent tier unlocked (Research)
# FLAGS for spec review (ladder not changed): r1 3 of 4 passed (only Bloodclot left); objective stale (40/41, not 37/41); r2 count stale (17 at tier 4 now, not 18; the 4 named still at 4); r3 counts stale (15 at 5, 8 at 6, not 11/8); ladder has no rung for the tier 7 (Verisimilitude) Pulse names 2026-10-19
stages:
  - {stage: "Late W7", label: "Find the last missing artifact: Bloodclot", note: "Ladder r1; tier 0 = not found. Artifact find levers (Pulse 11-16: Black Star, ballot week)", source: "AutoReview", date: "2026-11-27",
     drivers: [{name: "Bloodclot tier", data: "account.sailing.artifacts[name=Bloodclot].acquired"}, {name: "Artifact find chance, boat A before captain", data: "account.sailing.boats.0.artifactChance.additiveNoCaptain"}]}
  - {stage: "Late W7", label: "Artifacts at tier 4 -> 5 (Gummy Orb, Fury Relic, Weatherbook, Crystal Steak...)", note: "Ladder r2; Griffy 09-21 sailing speed + artifact chance first", source: "AutoReview", date: "2026-11-27",
     drivers: [{name: "Gummy Orb tier", data: "account.sailing.artifacts[name=Gummy_Orb].acquired", target: 5}, {name: "Fury Relic tier", data: "account.sailing.artifacts[name=Fury_Relic].acquired", target: 5}, {name: "Weatherbook tier", data: "account.sailing.artifacts[name=Weatherbook].acquired", target: 5}, {name: "Crystal Steak tier", data: "account.sailing.artifacts[name=Crystal_Steak].acquired", target: 5}]}
  - {stage: "Practical Max", label: "Artifacts at tier 5 -> 6", note: "Ladder r3; Research unlocks the Transcendent tier (Griffy 02-21)", source: "AutoReview", date: "2026-11-27",
     drivers: [{name: "Transcendent tier unlocked", data: "account.research.transcendentArtifactsUnlocked"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (415, newest first)
**6 claims are newer than the guide above: recheck it.**
### No date (never beats a dated claim)
- 3D printer makes more per hour than spore farming and probably sailing too (Griffy, [MTn3MS1e1PU 11:04:37](https://youtu.be/MTn3MS1e1PU?t=39877))
- Will not have enough flies to get close to what is needed (Griffy, [iMPdXEXMj7g 08:24:42](https://youtu.be/iMPdXEXMj7g?t=30282))
- Shaker sea bubble is too far away to reach in time. (Griffy, [_nfvmtYPP8o 02:29:49](https://youtu.be/_nfvmtYPP8o?t=8989))
- World five brings an arcade system and sailing and farming. (Griffy, [gCL9dimuHPs 03:12:21](https://youtu.be/gCL9dimuHPs?t=11541))
- Get megalodon before world three and fine. (Griffy, [gCL9dimuHPs 07:59:43](https://youtu.be/gCL9dimuHPs?t=28783))
- Early Megalodon trophy gives 30 defense and would be the biggest early game upgrade carrying him until World 4 (Griffy, [L8cfVHUE1qQ 08:10:26](https://youtu.be/L8cfVHUE1qQ?t=29426))
### 2026
- Magni pet 25x sailing loot, 5x artifact find; plus version 100x sailing loot, 400x captain XP, 20x artifact find. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Magnificence and palette are the two things people typically miss when pushing later artifacts like verisimilitude tier. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Fixed Obsidian Artifact from sailing not giving a seventh legend talent point at verisimilitude tier. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- Fixed Shim Lantern and Dream Catcher artifacts not giving full bonus at verisimilitude tier; Dream Catcher display looks lower but actual effect is higher. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- In a few weeks pure opal romball and another Silkroad nano chip arrive and are very powerful (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- If you missed Shiny Week get those tortoises now and work on the two million Lumi brackets as both are significant bonuses (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- Prepare your Ice Age 3 CDs for the emerald romball week (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- Sapphire navette in the jewel spinner gives all stat which is nice to have (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- Hard farm Fury Relic; at Eldritch it gives 75 max book levels. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Putting boxes into sailing because it goes up to 800 while many others cap at 400 (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Ramp library book speed because close to fury relic. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Save Bottled Wind for Fury Relic; each is six hours. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Eldritch 10 AD Tablet turned 12-day trips into three hours. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Take captains with double loot value once speed is enough. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Upgrade boat speed and hop between maps for loot value to reach thresholds, so claims are not taking 12 days. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Pick captains with double loot value and good stats for boats. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Hard farming one cloud/artifact means other characters should not farm other maps since it reduces chances for the target map. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Eldrich fury relic (+75) enables level 200 talents which makes the active pusher viable. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Crate boxes boost printer sample size lab sailing and percent AFK counts for sailing cooking construction (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Eldrich artifacts are tier three (normal, ancient, Eldrich) giving bigger bonuses; important later for fury artifact. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Fury relic gives 25 max talent book levels at the library. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Sending other boats elsewhere lowers your chances at the artifact you are hard farming. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Meal max level plus 20 from sailing on top of 30 max; column, ancient, and later Eldrich and Jade/Borium artifacts each add plus 10. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Eldrich 1080 tablet gives 748% sailing speed turning a 12 day cloud trip into about 3 hours. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Bottled winds last 6 hours rather than 2 so he used them for the fury relic. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Fury relic is the hardest cloud artifact to get; needs Eldrich which has very low chance; didn't get it. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Skip ahead to the disproportionately good artifacts rather than only doing the easy ones in order. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Fury Relic gives max talent book at the Library and is worth skipping ahead for. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Winds lantern is crazy strong. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Missing monument multi on artifact find chance (justice multi) is the main thing holding sailing back. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Skip ahead for the strongest artifacts: Fury Relic, Winz Lantern, Onyx Lantern, Pointagon. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Justice monument bonus multi can reach about 7x and multiplies artifact find; often the missing piece. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Push the Menagerie to unlock Nightmariner boats, a big artifact find deal. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Hole justice is a big artifact chance source; get justice bonus multi up to about 7x as it multiplies artifact chance. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Even a hit or two on justice bonus multi converts to a lot of artifact find chance even off merit reward multi. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Regular captains on sailing give artifact find chance; hunt for those. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Player at rank 19 lacks Night Mariner; push Luminous menagerie to get Mariners as it is a big artifact find boost. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Once loot value is decent go back to earlier maps for materials to upgrade other boats; boats at level 50 to 60 (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Got MSA sailing super bit so raising tower defense power now affects sailing speed; 19% damage there (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Unlock three captains and put them in boats on easiest map since weak sailing speed (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Wait for big gold trades before dumping resources; each boat uses different resource for loot value and speed (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- In later boats it is fine to dump all resources unless waiting for a trade (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Once boats have good loot value, send some back to early islands for upgrade materials. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Loot and speed upgrades use different resources, so dump materials unless saving for a trade. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Tortoise is the 11th shiny critter unlocked from the Jade Emporium in World 6 and gives a healthy amount of tomb points. (Pulse 2026-11-20, [NfjrxaFR91w 0:0](https://youtu.be/NfjrxaFR91w?t=0))
- Fury relic on Fungi Meadows island gives 25*7 library max thanks to similitude bonus. (Pulse 2026-11-18, [gW6tm8ZXZY0 0:0](https://youtu.be/gW6tm8ZXZY0?t=0))
- Consider the powerful artifact-find bonus because this account still needs more artifacts. (Pulse 2026-11-16, [glvAam8Mol8 00:09:03](https://youtu.be/glvAam8Mol8?t=543))
- Artifact progress is constrained without the new pet and pet-plus bonuses; take advantage of the upcoming ballot week. (Pulse 2026-11-16, [glvAam8Mol8 00:06:04](https://youtu.be/glvAam8Mol8?t=364))
- Justice artifact find chance has a hard cap; failing to maximize it can explain being stuck finding new artifacts. (Pulse 2026-11-13, [0DX3KPt_VlM 00:05:08](https://youtu.be/0DX3KPt_VlM?t=308))
- R6 god rank needs gold bars from sailing (Pulse 2026-11-09, [HBSm_S8tUEY 00:08:42](https://youtu.be/HBSm_S8tUEY?t=522))
- Ashen urn artifact gives up to 1600 extra percent divinity (Pulse 2026-11-09, [HBSm_S8tUEY 00:10:14](https://youtu.be/HBSm_S8tUEY?t=614))
- Blobby supplies substantial gold that funds additional crew members and boats. (Griffy 2026-11-07, [__0_dvPFI_E 00:16:16](https://youtu.be/__0_dvPFI_E?t=976))
- He wants additional boat speed and some cheap loot-value upgrades. (Griffy 2026-11-07, [__0_dvPFI_E 00:16:02](https://youtu.be/__0_dvPFI_E?t=962))
- He relies on token-enabled procs to progress Sailing despite low boat speed. (Griffy 2026-11-07, [__0_dvPFI_E 00:14:54](https://youtu.be/__0_dvPFI_E?t=894))
- Boats upgrade as more upgrades are purchased. (Griffy 2026-11-07, [__0_dvPFI_E 00:16:09](https://youtu.be/__0_dvPFI_E?t=969))
- Unstable requarium reduces damage and must be taken to the coral cave guardian by snaking through world 7 map (Pulse 2026-11-03, [WlOf805X5uI 00:03:04](https://youtu.be/WlOf805X5uI?t=184))
- Go to Shimmer Island for a new DPS record; his is 1.6e45 up from about e43. (Pulse 2026-10-31, [6JgdYbiEKus 00:16:49](https://youtu.be/6JgdYbiEKus?t=1009))
- For artifact farming use minimum chest second or third then first minimum chest with all boats in harbor and click to get 60 chests instead of 30. (Pulse 2026-10-31, [_wJJ9siUFLk 00:26:09](https://youtu.be/_wJJ9siUFLk?t=1569))
- De-level unending research on the siege breaker so boats wait in harbor and always get first-tier chest; doubles artifact attempts; hourly claims like 54 minutes. (Pulse 2026-10-31, [_wJJ9siUFLk 00:26:40](https://youtu.be/_wJJ9siUFLk?t=1600))
- Extra boats give an extra chest each so 40 chests instead of 30; any edge on artifact finding is worthwhile. (Pulse 2026-10-31, [_wJJ9siUFLk 00:27:43](https://youtu.be/_wJJ9siUFLk?t=1663))
- Black star artifact find chance is huge: one click took it from about 130 to 300 and another could reach 600 plus. (Pulse 2026-10-31, [_wJJ9siUFLk 00:28:13](https://youtu.be/_wJJ9siUFLk?t=1693))
- The new magni pet is strong but also use the gaming palette bright cyan and two black stars before complaining. (Pulse 2026-10-31, [_wJJ9siUFLk 00:28:44](https://youtu.be/_wJJ9siUFLk?t=1724))
- Return for the skipped Ankh artifact and resources before further cloud exploration, using trades to upgrade boats. (Griffy 2026-10-28, [C2oiRVIpmq8 01:12:26](https://youtu.be/C2oiRVIpmq8?t=4346))
- Keep one boat available and upgrade the others toward one hundred loot value for more resources. (Griffy 2026-10-28, [C2oiRVIpmq8 01:13:01](https://youtu.be/C2oiRVIpmq8?t=4381))
- Choose captains with speed or loot value; prioritize speed now, then loot value. (Griffy 2026-10-28, [C2oiRVIpmq8 01:13:26](https://youtu.be/C2oiRVIpmq8?t=4406))
- Boat speed must improve as sailing upgrade costs increase. (Griffy 2026-10-28, [C2oiRVIpmq8 01:12:26](https://youtu.be/C2oiRVIpmq8?t=4346))
- Rush AD Tablet? to ancient for a large Sailing-speed increase. (Griffy 2026-10-28, [C2oiRVIpmq8 00:14:35](https://youtu.be/C2oiRVIpmq8?t=875))
- Hole progression also supplies Slab discoveries, which matter for Sailing. (Griffy 2026-10-28, [C2oiRVIpmq8 00:05:48](https://youtu.be/C2oiRVIpmq8?t=348))
- An artifact grants thirty-percent damage per power of ten construction build rate. (Griffy 2026-10-28, [C2oiRVIpmq8 00:14:01](https://youtu.be/C2oiRVIpmq8?t=841))
- An artifact allows filtering delivered chest rarities to declutter the loot pile. (Griffy 2026-10-28, [C2oiRVIpmq8 00:14:09](https://youtu.be/C2oiRVIpmq8?t=849))
- Additional Slab discoveries raise sailing speed and shorten the demonstrated trips to two hours. (Griffy 2026-10-28, [C2oiRVIpmq8 01:11:53](https://youtu.be/C2oiRVIpmq8?t=4313))
- He leaves the chest filter at baseline and relies on Siege Breaker's ability to cycle chests. (Griffy 2026-10-28, [C2oiRVIpmq8 00:14:13](https://youtu.be/C2oiRVIpmq8?t=853))
- AD Tablet? increases Sailing speed by four percent per ten Slab items beyond five hundred. (Griffy 2026-10-28, [C2oiRVIpmq8 00:14:22](https://youtu.be/C2oiRVIpmq8?t=862))
- Level 600 boats and the free-to-play pet big for artifact find; finishing previous tier earlier gives passive find chance. (Pulse 2026-10-23, [kbgSJRuGMRE 00:22:22](https://youtu.be/kbgSJRuGMRE?t=1342))
- Night marina bonuses no longer given before unlocking from luminous menagerie; explains artifact and captain XP drop; unlock night marinas as 14th unlock (Pulse 2026-10-21, [zGmPm34UJzs 00:07:05](https://youtu.be/zGmPm34UJzs?t=425))
- Extra value for all sailing treasure is a big multi; level 5 already 2x; scales slowly. (Pulse 2026-10-21, [WBhBkFer4bc 00:05:40](https://youtu.be/WBhBkFer4bc?t=340))
- Sailing treasure boost gives major increases across captains; costs very high even from minimal investment. (Pulse 2026-10-21, [WBhBkFer4bc 00:06:11](https://youtu.be/WBhBkFer4bc?t=371))
- Today's plan: unlock the new boat type from Jellyfish Majore (Griffy 2026-10-20, [twitch2906208204 00:17:37](https://youtu.be/twitch2906208204?t=1057))
- Noticed multiplier rises the more you level up ships; thought it was just level 600 (Griffy 2026-10-20, [twitch2906208204 00:23:41](https://youtu.be/twitch2906208204?t=1421))
- Spread boats and captains across all remaining islands past that point to collect currency for upgrades. (Pulse 2026-10-19, [DiimMepKdIs 00:01:01](https://youtu.be/DiimMepKdIs?t=61))
- Care about divinity somewhat because it boosts artifacts, which give extra talent levels. (Pulse 2026-10-19, [DiimMepKdIs 00:11:17](https://youtu.be/DiimMepKdIs?t=677))
- Night marina artifact chance bonus appears bugged, giving about 1.5-1.6x instead of presumably 537x; maybe skip until confirmed. (Pulse 2026-10-19, [DiimMepKdIs 00:22:06](https://youtu.be/DiimMepKdIs?t=1326))
- After hitting the wall, skip ahead and try to get the fungi meadows artifact. (Pulse 2026-10-19, [DiimMepKdIs 00:00:30](https://youtu.be/DiimMepKdIs?t=30))
- Extra income from new boats lets you level speed and loot a lot; worth a couple of rotations. (Pulse 2026-10-19, [DiimMepKdIs 00:01:01](https://youtu.be/DiimMepKdIs?t=61))
- Night arenas bonus does not appear to be working correctly; explained later. (Pulse 2026-10-19, [DiimMepKdIs 00:01:32](https://youtu.be/DiimMepKdIs?t=92))
- Vera Similitude is the new world five artifact tier; first half is easy, then a brick wall around the middle range. (Pulse 2026-10-19, [DiimMepKdIs 00:00:30](https://youtu.be/DiimMepKdIs?t=30))
- New artifact tier gives 7x versus the previous 6x, and its talent levels are always ones to rush. (Pulse 2026-10-19, [DiimMepKdIs 00:01:32](https://youtu.be/DiimMepKdIs?t=92))
- Keeping ships making trips with Unending Loot Search supplies more Sailing XP, though chest quantity can sometimes be preferable. (Griffy 2026-10-16, [yxgmoZQ59mY 01:03:48](https://youtu.be/yxgmoZQ59mY?t=3828))
- Menagerie artifacts are cheap and you should buy them almost immediately (Pulse 2026-10-16, [NEQ-qRLEfC4 00:10:19](https://youtu.be/NEQ-qRLEfC4?t=619))
- Do not expect frequent new unlocks when the chance is only three percent. (Griffy 2026-10-16, [yxgmoZQ59mY 00:21:29](https://youtu.be/yxgmoZQ59mY?t=1289))
- V-Man is best to AFK on this map because it rerolls into pure pearls; a bug means no benefit unless you reroll into it (Pulse 2026-10-16, [R2Tm1pY_1Ls 00:15:48](https://youtu.be/R2Tm1pY_1Ls?t=948))
- Getting a new artifact reduces your current buff so it nerfs your account; maybe don't do sailing for now (Pulse 2026-10-16, [wL0qRyP7GGU 00:22:03](https://youtu.be/wL0qRyP7GGU?t=1323))
- Menagerie unlocks a new sailing artifact tier and a new sailing boat type (Pulse 2026-10-16, [NEQ-qRLEfC4 00:00:31](https://youtu.be/NEQ-qRLEfC4?t=31))
- Enigma Fragment sailing artifact is now the Blood Clock and gives a new jelly operator bonus (Pulse 2026-10-16, [NEQ-qRLEfC4 00:02:03](https://youtu.be/NEQ-qRLEfC4?t=123))
- Sailing loot value buffed as captain loot bonus is now its own multiplier instead of additive (Pulse 2026-10-16, [NEQ-qRLEfC4 00:06:09](https://youtu.be/NEQ-qRLEfC4?t=369))
- Unending Loot Search lets ships upgrade previous chests when the loot pile is almost full instead of filling the pile. (Griffy 2026-10-16, [yxgmoZQ59mY 01:03:34](https://youtu.be/yxgmoZQ59mY?t=3814))
- Bug with new world 5 artifact types: the seventh tier gives 1x instead of the intended multiplier (Pulse 2026-10-16, [wL0qRyP7GGU 00:20:30](https://youtu.be/wL0qRyP7GGU?t=1230))
- Instead of multiplying from 5x to 6x the new tier gives only 1x (Pulse 2026-10-16, [wL0qRyP7GGU 00:21:01](https://youtu.be/wL0qRyP7GGU?t=1261))
- Examples of the artifact bug: five extra bubbles a day becomes none and a 1430 total speed becomes about 200 (Pulse 2026-10-16, [wL0qRyP7GGU 00:21:32](https://youtu.be/wL0qRyP7GGU?t=1292))
- He gives up 15% damage to connect a 1.5-times artifact find chance bonus. (Griffy 2026-10-16, [yxgmoZQ59mY 01:02:46](https://youtu.be/yxgmoZQ59mY?t=3766))
- Divinity week is back and next patch requires Divinity pushed, specifically Coral keys (world 7 mechanic) and God ranks progressed. (Pulse 2026-10-15, [Ub4rZe7SKdI 00:00:32](https://youtu.be/Ub4rZe7SKdI?t=32))
- Right-hand upgrades are likely spelunk auto read, a new tier of sailing artifacts, and the coral kid divinity mechanic. (Pulse 2026-10-14, [NlppEKJNCZM 00:12:45](https://youtu.be/NlppEKJNCZM?t=765))
- Wait for good sailing trades to support upgrades. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:28:38](https://youtu.be/N5yJ4-tZLbY?t=1718))
- Finish preparations before claiming characters so potential AFK procs benefit the relevant systems. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:30:10](https://youtu.be/N5yJ4-tZLbY?t=1810))
- Wait for another captain slot before deploying the fourth boat. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:29:09](https://youtu.be/N5yJ4-tZLbY?t=1749))
- Buy a boat and primarily upgrade speed toward the displayed hundred range. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:29:09](https://youtu.be/N5yJ4-tZLbY?t=1749))
- Rubik's Cube provides additional damage. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:29:39](https://youtu.be/N5yJ4-tZLbY?t=1779))
- He favors pushing Emerald Relic and then the damage-granting Hippo artifact over the alternatives discussed. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:29:39](https://youtu.be/N5yJ4-tZLbY?t=1779))
- Enable faster Sailing chest claims. (Griffy 2026-09-27, [GgGwaPlW90M 00:12:53](https://youtu.be/GgGwaPlW90M?t=773))
- Balloons cannot be used to increase Sailing XP. (Griffy 2026-09-27, [GgGwaPlW90M 00:38:27](https://youtu.be/GgGwaPlW90M?t=2307))
- Consider two-hour claims on your characters for maximum chances to pull key artifacts. (Pulse 2026-09-23, [sVgWWP15yak 00:00:31](https://youtu.be/sVgWWP15yak?t=31))
- Prioritize sailing speed and artifact find chance because current sailing speed is very poor. (Griffy 2026-09-21, [KHuU392EW-4 00:59:32](https://youtu.be/KHuU392EW-4?t=3572))
- Prioritize sailing speed and artifact chance plus summoning and Rift Slug to increase maximum library talent levels. (Griffy 2026-09-21, [KHuU392EW-4 01:08:20](https://youtu.be/KHuU392EW-4?t=4100))
- Fauxory Tusk is valuable for artifact chance; the printer artifact is less useful while samples reset frequently. (Griffy 2026-09-21, [KHuU392EW-4 00:16:05](https://youtu.be/KHuU392EW-4?t=965))
- Trade treasures for gold bars to upgrade boats or buy captain slots; higher loot value strengthens this progression. (Griffy 2026-09-21, [KHuU392EW-4 00:15:34](https://youtu.be/KHuU392EW-4?t=934))
- Boaty Bubble increases boat sailing speed. (Griffy 2026-09-21, [KHuU392EW-4 01:03:47](https://youtu.be/KHuU392EW-4?t=3827))
- Sailor at Heart can convert an AFK claim into equal sailing time. (Griffy 2026-09-21, [KHuU392EW-4 01:06:17](https://youtu.be/KHuU392EW-4?t=3977))
- Golden Hamsters from World 5 add sailing-proc chance and stack with Sailor at Heart. (Griffy 2026-09-21, [KHuU392EW-4 01:06:17](https://youtu.be/KHuU392EW-4?t=3977))
- He considers distant voyages because roughly 360 stored AFK days could produce large Omniphau sailing progress. (Griffy 2026-09-21, [KHuU392EW-4 00:16:36](https://youtu.be/KHuU392EW-4?t=996))
- Expertly sale gives straight sailing XP; good; global talents work now (Pulse 2026-09-20, [DWEVaYI4iWA 00:41:28](https://youtu.be/DWEVaYI4iWA?t=2488))
- Captain Pep talk gives all captains more XP from adventures; yes good (Pulse 2026-09-20, [DWEVaYI4iWA 00:41:58](https://youtu.be/DWEVaYI4iWA?t=2518))
- At sailing boat level 400+ boats become undead battalion with 3x treasure find 3x speed and higher artifact find chance. (Pulse 2026-09-02, [oRTdKQdYJv0 00:16:49](https://youtu.be/oRTdKQdYJv0?t=1009))
- He maxed his artifacts without investing in the artifact find chance; it is a shortcut but other sources exist. (Pulse 2026-09-02, [oRTdKQdYJv0 00:17:50](https://youtu.be/oRTdKQdYJv0?t=1070))
- Black market (page two, unlocked by clearing page one) has a boat discount making sailing boat upgrades 30% cheaper. (Pulse 2026-08-29, [oEq-mndoO64 00:01:32](https://youtu.be/oEq-mndoO64?t=92))
- Class level and slab boosting effects from sailing artifacts add divinity gains. (Pulse 2026-08-28, [NMXC6aFcceM 00:24:59](https://youtu.be/NMXC6aFcceM?t=1499))
- Siegebreaker provides sailing bonuses. (Griffy 2026-08-03, [ypb7kpQov30 00:01:31](https://youtu.be/ypb7kpQov30?t=91))
- Litterfish grants 1.25-times artifact find chance. (Griffy 2026-07-19, [8C9vFwK6bUg 00:16:46](https://youtu.be/8C9vFwK6bUg?t=1006))
- Glimbo grants 1.6-times kills and doubles sailing artifact find chance. (Griffy 2026-07-19, [8C9vFwK6bUg 00:32:16](https://youtu.be/8C9vFwK6bUg?t=1936))
- After clearing another cloud prioritize the sailing-speed artifact. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:31:06](https://youtu.be/ycZCe2N0Uzc?t=1866))
- Further sailing progression is waiting on more gold. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:31:36](https://youtu.be/ycZCe2N0Uzc?t=1896))
- Keep upgrading sailing and work toward stronger later captains. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:43:50](https://youtu.be/kD7KZ5zX6Ss?t=2630))
- The account already has Eldritch Fury Relic and should have much better talent levels. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:43:20](https://youtu.be/kD7KZ5zX6Ss?t=2600))
- Research square G7 unlocks The Mall island with four artifacts, plus artifact find. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Sushi station update adds sushi station mechanic to World 7, new super bits, and a new sailing island. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Mall has four artifacts: research points per tier, 1.5x minehead damage in depth charge minigame, more sushi bucks, and Enigma fragment (not implemented). (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Save gold for more captains while prioritizing inexpensive ship-speed upgrades over loot value. (Griffy 2026-03-10, [UGgnjvIRdms 00:21:24](https://youtu.be/UGgnjvIRdms?t=1284))
- Assign one ship to Desert for gold and one to Safari for artifacts. (Griffy 2026-03-10, [UGgnjvIRdms 00:20:54](https://youtu.be/UGgnjvIRdms?t=1254))
- Gold Relic grows samples daily up to its duration cap and resets growth when a new sample is taken. (Griffy 2026-03-10, [UGgnjvIRdms 00:20:24](https://youtu.be/UGgnjvIRdms?t=1224))
- A later sailing artifact multiplies Shimmer bonuses and makes accumulated skill efficiency extremely strong. (Griffy 2026-03-10, [UGgnjvIRdms 01:00:50](https://youtu.be/UGgnjvIRdms?t=3650))
- Research unlocks the difficult Transcendent artifact tier. (Griffy 2026-02-21, [jvcxwsBebQI 00:01:31](https://youtu.be/jvcxwsBebQI?t=91))
- Save Bottled Wind and fertilizer for later focused pushes rather than using them immediately. (Griffy 2026-02-06, [vddJMeFmq3k 00:34:20](https://youtu.be/vddJMeFmq3k?t=2060))
- Use saved wind when focusing on a specific artifact to maximize acquisition chances. (Griffy 2026-02-06, [vddJMeFmq3k 00:34:20](https://youtu.be/vddJMeFmq3k?t=2060))
- The shrine artifact applies shrine bonuses from any map in their world. (Griffy 2026-02-06, [vddJMeFmq3k 00:23:36](https://youtu.be/vddJMeFmq3k?t=1416))
- The acquired tusk artifact scales its bonus with sailing level. (Griffy 2026-02-06, [vddJMeFmq3k 00:23:36](https://youtu.be/vddJMeFmq3k?t=1416))
- Choose artifact find chance before obtaining all artifacts and sailing speed after obtaining them. (Griffy 2026-01-29, [Rr5KiEflTWE 00:15:16](https://youtu.be/Rr5KiEflTWE?t=916))
- Reaching the final artifacts requires enormous sailing speed. (Griffy 2026-01-29, [Rr5KiEflTWE 00:07:39](https://youtu.be/Rr5KiEflTWE?t=459))
- Farming is very slow and harder to progress than sailing. (Griffy 2026-01-29, [Rr5KiEflTWE 00:21:26](https://youtu.be/Rr5KiEflTWE?t=1286))
- Sailing ballot multiplies captain XP gain and sailing speed. (Griffy 2026-01-29, [Rr5KiEflTWE 00:07:39](https://youtu.be/Rr5KiEflTWE?t=459))
- Sailing speed remains important throughout most sailing progression. (Griffy 2026-01-29, [Rr5KiEflTWE 00:08:09](https://youtu.be/Rr5KiEflTWE?t=489))
- Artifact find ballot multiplies artifact discovery chance. (Griffy 2026-01-29, [Rr5KiEflTWE 00:14:44](https://youtu.be/Rr5KiEflTWE?t=884))
- Captain levels probably contribute to Tome score. (Griffy 2026-01-29, [Rr5KiEflTWE 00:08:09](https://youtu.be/Rr5KiEflTWE?t=489))
- Save early gold for more captains and boats rather than immediately upgrading existing ones. (Griffy 2026-01-15, [gPQrOK53BDI 00:51:33](https://youtu.be/gPQrOK53BDI?t=3093))
- Moai Head makes shrine bonuses apply from any map while shrine leveling still requires the correct map or world. (Griffy 2026-01-15, [gPQrOK53BDI 00:50:30](https://youtu.be/gPQrOK53BDI?t=3030))
- Maneki Cat increases monster coin gains. (Griffy 2026-01-15, [gPQrOK53BDI 00:51:01](https://youtu.be/gPQrOK53BDI?t=3061))
- Ruble Cuble grants total damage percentage. (Griffy 2026-01-15, [gPQrOK53BDI 00:51:01](https://youtu.be/gPQrOK53BDI?t=3061))
- Fauxory Tusk grants artifact chance based on sailing level. (Griffy 2026-01-15, [gPQrOK53BDI 00:51:01](https://youtu.be/gPQrOK53BDI?t=3061))
- Later captains can prioritize double loot value once sufficient sailing speed is established. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:09:16](https://youtu.be/Rh_Oj08oB8A?t=556))
- Replace low base roll captains with stronger base rolls because the replacements eventually surpass them at equal levels. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:11:19](https://youtu.be/Rh_Oj08oB8A?t=679))
- Assign the captain to a boat and drag that boat to Safari Island on the map. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:07:12](https://youtu.be/Rh_Oj08oB8A?t=432))
- Drag boats to islands for artifacts or clouds to discover new islands. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:07:42](https://youtu.be/Rh_Oj08oB8A?t=462))
- Remove a captain from its boat before deleting it to make space for a replacement. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:08:13](https://youtu.be/Rh_Oj08oB8A?t=493))
- Prioritize captain loot value and boat speed. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:08:45](https://youtu.be/Rh_Oj08oB8A?t=525))
- Focus first on artifact unlocks with selected early artifact upgrades when useful. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:09:48](https://youtu.be/Rh_Oj08oB8A?t=588))
- Prioritize unlocking captain slots and boat slots. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:11:19](https://youtu.be/Rh_Oj08oB8A?t=679))
- Enable boat identity display to see which captain runs each boat. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:12:20](https://youtu.be/Rh_Oj08oB8A?t=740))
- Loot pile rows correspond to island order and reveal which island supplies a needed upgrade material. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:12:50](https://youtu.be/Rh_Oj08oB8A?t=770))
- Save quest rewarded Bottled Wind and Gaming Fertilizer for later. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:21:32](https://youtu.be/Rh_Oj08oB8A?t=1292))
- Keep equal numbers of captains and boats so every captain can sail. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:11:49](https://youtu.be/Rh_Oj08oB8A?t=709))
- Do not buy Miracle Chests despite twenty times treasure and thirty times artifact chance. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:15:55](https://youtu.be/Rh_Oj08oB8A?t=955))
- Avoid buying Bottled Wind unless spending heavily. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:15:55](https://youtu.be/Rh_Oj08oB8A?t=955))
- Active waiting does not speed sailing; gaming is the main actively operated world five skill. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:46:42](https://youtu.be/Rh_Oj08oB8A?t=2802))
- Artifacts progress from normal to ancient then Eldritch after a rift unlock. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:09:48](https://youtu.be/Rh_Oj08oB8A?t=588))
- Sovereign artifact access unlocks in world six. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:09:48](https://youtu.be/Rh_Oj08oB8A?t=588))
- The shown artifact related purchase is poor value now that Eldritch and Sovereign tiers exist. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:16:25](https://youtu.be/Rh_Oj08oB8A?t=985))
- Sailing is shared across the account and is Siege Breaker's specialty. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:07:12](https://youtu.be/Rh_Oj08oB8A?t=432))
- Buying more sailors requires sailing levels. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:07:12](https://youtu.be/Rh_Oj08oB8A?t=432))
- The loot pile displays ordinary island materials on the left and rare materials on the right. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:07:12](https://youtu.be/Rh_Oj08oB8A?t=432))
- Spend island treasure through the crew menu to upgrade boats. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:07:42](https://youtu.be/Rh_Oj08oB8A?t=462))
- Boat slots and captain slots are separate upgrades. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:08:13](https://youtu.be/Rh_Oj08oB8A?t=493))
- Boats have loot value and speed upgrades. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:08:13](https://youtu.be/Rh_Oj08oB8A?t=493))
- Captains can roll two perks including loot value and speed and artifact chance and cloud discovery rate. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:08:45](https://youtu.be/Rh_Oj08oB8A?t=525))
- Find artifacts for bonuses and find them again at lower odds to upgrade them. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:09:16](https://youtu.be/Rh_Oj08oB8A?t=556))
- New captains begin at level one and their perk values rise as they level. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:10:18](https://youtu.be/Rh_Oj08oB8A?t=618))
- The displayed upgrades raise speed from ten to fifteen and loot value from zero to ten. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:11:49](https://youtu.be/Rh_Oj08oB8A?t=709))
- Artifact odds cannot be directly upgraded through boat upgrades. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:11:49](https://youtu.be/Rh_Oj08oB8A?t=709))
- Island materials fund boat upgrades and some later alchemy bubbles. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:12:20](https://youtu.be/Rh_Oj08oB8A?t=740))
- Treasure becomes available only when a boat returns to the home island. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:13:20](https://youtu.be/Rh_Oj08oB8A?t=800))
- Sailing materials stay in a separate loot pile and do not consume ordinary storage space. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:13:51](https://youtu.be/Rh_Oj08oB8A?t=831))
- Base sailing time cannot fall below two hours without special minimum time bonuses. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:13:51](https://youtu.be/Rh_Oj08oB8A?t=831))
- Siege Breaker and shiny pet bonuses can reduce minimum sailing time. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:13:51](https://youtu.be/Rh_Oj08oB8A?t=831))
- Farther islands require more sailing speed and the shown next island takes ten hours. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:14:22](https://youtu.be/Rh_Oj08oB8A?t=862))
- The later example says six hours yields two trips and two chests on a three hour route. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:14:54](https://youtu.be/Rh_Oj08oB8A?t=894))
- Each completed trip supplies a chest with ordinary materials and possible rare materials. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:14:54](https://youtu.be/Rh_Oj08oB8A?t=894))
- Task board and gem shop upgrades increase sailing chest capacity. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:15:24](https://youtu.be/Rh_Oj08oB8A?t=924))
- The creator estimates sailing contains around twelve islands. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:09:16](https://youtu.be/Rh_Oj08oB8A?t=556))
- The speaker illustrates perk growth with arbitrary numbers rather than an exact leveling formula. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:10:48](https://youtu.be/Rh_Oj08oB8A?t=648))
- The creator believes the first four boats primarily use gold bars for upgrades. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:11:49](https://youtu.be/Rh_Oj08oB8A?t=709))
- The speaker initially describes a three hour trip as three hours outbound plus three hours returning. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:13:20](https://youtu.be/Rh_Oj08oB8A?t=800))
- Chest capacity limits accumulated rewards; the creator's main holds twenty nine and estimates starting capacity around seven. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:15:24](https://youtu.be/Rh_Oj08oB8A?t=924))
### 2025
- Push world five to begin sailing because its bonuses provide major gains. (Griffy 2025-12-27, [KZH_HUZf8rc 00:43:21](https://youtu.be/KZH_HUZf8rc?t=2601))
- Brown 7 Davy Jones return gives same stats as gem shop item and cuts minimum travel time; not suggested as sailing is hourly checked anyway (~56-58 min). (Griffy 2025-11-10, [GIs09k2bhkY 00:16:27](https://youtu.be/GIs09k2bhkY?t=987))
- Four new artifacts: gallery trophy slots, legend talent points, bigger spelunking lore bonuses, one TBD (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- New artifact tier above sovereign called omnipotent; keep doing 2-hour clicks to get them (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Sailing bonuses can increase the value of sigils so they are not as small as they look (Nocturne 2025-04-27, [mpiBSlozwp0 00:15:26](https://youtu.be/mpiBSlozwp0?t=926))
- Loot value and nugget regen belong in the same spot because neither is needed once boats are leveled or the nugget is complete. (Griffy 2025-01-02, [6Xx0tTVFLBE 00:17:55](https://youtu.be/6Xx0tTVFLBE?t=1075))
### 2024
- Second sailing artifact lucky cat (Maneki?) gives money percent based on highest level character. (Griffy 2024-09-07, [A3uRaOEOENU 00:05:05](https://youtu.be/A3uRaOEOENU?t=305))
- Instead of buying ancient artifacts get golden hampter and wait for the procs (Griffy 2024-04-27, [25bteJumfjg 00:02:03](https://youtu.be/25bteJumfjg?t=123))
- Miracle jacks give a miracle chest with 20x treasure and 30x artifact chance daily; three per day for 1035 gems (Griffy 2024-04-27, [25bteJumfjg 00:23:03](https://youtu.be/25bteJumfjg?t=1383))
- Sovereign artifacts add tier past eldritch in sailing; also turtle critter for trapping; three Edge Island artifacts and three lab jewels (Nocturne 2024-04-13, [HxHr785Sw2E 00:27:15](https://youtu.be/HxHr785Sw2E?t=1635))
- Sovereign artifacts give extra tier past eldritch for each bonus (Nocturne 2024-04-13, [HxHr785Sw2E 00:31:51](https://youtu.be/HxHr785Sw2E?t=1911))
- Ender Captain is a new captain type unlockable (Nocturne 2024-04-13, [HxHr785Sw2E 00:27:46](https://youtu.be/HxHr785Sw2E?t=1666))
- Chilled yarn artifact in sailing increases golden food effect bonus even more. (Griffy 2024-03-08, [pQYFdshhF5M 00:05:38](https://youtu.be/pQYFdshhF5M?t=338))
- Golden hamper gummy candy gives a chance at more AFK sailing gains when claiming; get via DK crystal farm at trimmer worms. (Nocturne 2024-03-02, [2sZ62Yvmod4 00:09:20](https://youtu.be/2sZ62Yvmod4?t=560))
- Sailing artifacts for damage: Socrates the true lantern and opera mask (Nocturne 2024-02-16, [mV9FYO8jR10 00:25:36](https://youtu.be/mV9FYO8jR10?t=1536))
- Manakai cat artifact gives 6% more coins per level of highest class; easy to level bubonic conjuror via Grind Time (Nocturne 2024-02-16, [mV9FYO8jR10 00:26:09](https://youtu.be/mV9FYO8jR10?t=1569))
- Treasure Trove sigil gives 20% at max; the chilled yarn sailing artifact at eldritch form raises it to 60%. (Griffy 2024-01-13, [dPTRn1jxMP0 00:02:00](https://youtu.be/dPTRn1jxMP0?t=120))
### 2023
- Check sailing daily for new captains new artifacts and collect loot to trade for gold bars (Griffy 2023-11-20, [8mCjENh18nA 00:05:05](https://youtu.be/8mCjENh18nA?t=305))
- Isakin shrine need not be in the map if you have the lab bonus or sailing relic that makes it active anywhere. (Nocturne 2023-09-29, [daAA05qLfBA 00:04:38](https://youtu.be/daAA05qLfBA?t=278))
- Put more points into sailing crate for base agility. (Nocturne 2023-09-14, [25yYNTlhXvI 00:22:40](https://youtu.be/25yYNTlhXvI?t=1360))
- Frost relic gives skilling efficiency in worlds 1-3; can be tripled for 90 efficiency to trapping. (Nocturne 2023-09-14, [25yYNTlhXvI 00:28:50](https://youtu.be/25yYNTlhXvI?t=1730))
- Socrates relic gives base stats including up to 30% more agility. (Nocturne 2023-09-14, [25yYNTlhXvI 00:29:20](https://youtu.be/25yYNTlhXvI?t=1760))
- Frost relic gives 30% efficiency per tier for world 3 skills; 90% at eldritch form (Nocturne 2023-09-05, [Zf-w8n2wt-w 00:18:58](https://youtu.be/Zf-w8n2wt-w?t=1138))
- Socrates relic gives 10% stats per tier; 30% more wisdom at eldritch form (Nocturne 2023-09-05, [Zf-w8n2wt-w 00:19:28](https://youtu.be/Zf-w8n2wt-w?t=1168))
- Frost relic gives 30% efficiency per tier; at eldri form 90% efficiency to all world 1 2 3 skills. (Nocturne 2023-08-28, [Z8LlqZNpMPE 00:27:13](https://youtu.be/Z8LlqZNpMPE?t=1633))
- Chilled yarn gives a six times bonus to sigils helping golden foods and skill AFK gain. (Nocturne 2023-08-28, [Z8LlqZNpMPE 00:27:44](https://youtu.be/Z8LlqZNpMPE?t=1664))
- Socrates gives 10% stats per tier so 30% more all stats and strength. (Nocturne 2023-08-28, [Z8LlqZNpMPE 00:28:14](https://youtu.be/Z8LlqZNpMPE?t=1694))
- Fury relic gives more talent book levels which indirectly raises stats and fishing efficiency. (Nocturne 2023-08-28, [Z8LlqZNpMPE 00:27:44](https://youtu.be/Z8LlqZNpMPE?t=1664))
- Gold relic gives printer output bonus of 2-3% per day you don't sample. (Nocturne 2023-08-28, [Z8LlqZNpMPE 00:28:14](https://youtu.be/Z8LlqZNpMPE?t=1694))
- Frost relic gives 30% efficiency for skills in worlds 1-3 tripled to 90% including catching. (Nocturne 2023-08-20, [0WwgOEjn99s 00:25:39](https://youtu.be/0WwgOEjn99s?t=1539))
- Fury relic gives more max talent book level for library. (Nocturne 2023-08-20, [0WwgOEjn99s 00:26:10](https://youtu.be/0WwgOEjn99s?t=1570))
- Socrates relic gives 30% more all stats meaning 30% more agility. (Nocturne 2023-08-20, [0WwgOEjn99s 00:26:10](https://youtu.be/0WwgOEjn99s?t=1570))
- Gold relic gives 2-3% more printing output per day since last sample; sampling resets this bonus. (Nocturne 2023-08-20, [0WwgOEjn99s 00:26:40](https://youtu.be/0WwgOEjn99s?t=1600))
- Big P multiplies the minor link bonus of your gods in Divinity; requires first sailing material. (Griffy 2023-08-17, [C2NnNlefhBc 00:05:38](https://youtu.be/C2NnNlefhBc?t=338))
- Booty Bubbles are solid for early sailing but scale quickly and cap; almost A tier but top of B. (Griffy 2023-08-17, [C2NnNlefhBc 00:05:06](https://youtu.be/C2NnNlefhBc?t=306))
- Booty Bubbles give sailing speed for all boats; costs bits? so not atomable. (Griffy 2023-08-17, [C2NnNlefhBc 00:05:06](https://youtu.be/C2NnNlefhBc?t=306))
- Frost relic gives 30 skill efficiency for world 1-3 skills; with ancient and eldritch it is 90 for chopping. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:36:52](https://youtu.be/xbgzLX2lQWU?t=2212))
- Chilled yarn multiplies sigils; tripled by eldritch form (Nocturne 2023-08-12, [xbgzLX2lQWU 00:36:52](https://youtu.be/xbgzLX2lQWU?t=2212))
- Fury relic gives max talent levels; Socrates gives percent all stats tripled to 30 percent more wisdom. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:37:22](https://youtu.be/xbgzLX2lQWU?t=2242))
- Every sample resets the sailing relic; king dude lets you sample all 10 characters at once at max efficiency. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:39:55](https://youtu.be/xbgzLX2lQWU?t=2395))
- Star sign doubler only doubles selected star signs (Nocturne 2023-08-12, [xbgzLX2lQWU 00:36:20](https://youtu.be/xbgzLX2lQWU?t=2180))
- Gold relic boosts printer sampling output and grows (Nocturne 2023-08-12, [xbgzLX2lQWU 00:37:22](https://youtu.be/xbgzLX2lQWU?t=2242))
- Sailing relics multiply sigil bonuses about four or six times what is displayed. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:25:04](https://youtu.be/xbgzLX2lQWU?t=1504))
- Pius at Heart costs late-game sailing materials; bubble 23; good if pushing divinity to about 120. (Griffy 2023-08-06, [SCgEUkO39uw 00:06:09](https://youtu.be/SCgEUkO39uw?t=369))
- Frost relic gives 30 percent efficiency per tier (90 at eldritch) for skills in worlds 1-3 (Nocturne 2023-08-05, [97YE6IGmZWs 00:33:46](https://youtu.be/97YE6IGmZWs?t=2026))
- Fury relic gives more max talent book levels (Nocturne 2023-08-05, [97YE6IGmZWs 00:34:16](https://youtu.be/97YE6IGmZWs?t=2056))
- Socrates relic gives 10 all stats per tier (30 total) giving 30 more strength (Nocturne 2023-08-05, [97YE6IGmZWs 00:34:47](https://youtu.be/97YE6IGmZWs?t=2087))
- Chilled yarn multiplies sigil and alchemy bonuses and is tripled at eldritch for six times sigil bonus (Nocturne 2023-08-05, [97YE6IGmZWs 00:33:46](https://youtu.be/97YE6IGmZWs?t=2026))
- Gold relic multiplies printer output for every day you don't resample for all characters; hidden from stats (Nocturne 2023-08-05, [97YE6IGmZWs 00:34:47](https://youtu.be/97YE6IGmZWs?t=2087))
- Kattlekruk card gives passive sailing speed; level it up as much and as soon as possible (Nocturne 2023-07-08, [lKwvkxJHMzw 00:05:21](https://youtu.be/lKwvkxJHMzw?t=321))
- Artifact Trilobite Rock gives more multikill per damage tier (Nocturne 2023-05-23, [MwFgbP9j56U 00:14:27](https://youtu.be/MwFgbP9j56U?t=867))
- Trilobite Rock gives 50% at Ancient and 75% at Eldritch form (Nocturne 2023-05-23, [MwFgbP9j56U 00:15:02](https://youtu.be/MwFgbP9j56U?t=902))
- In World 5 crystal mobs drop golden hampter for sailing and golden nages for the all stat percent, making crystal farming important late. (Griffy 2023-05-08, [YLtD_LcK9ZQ 00:01:00](https://youtu.be/YLtD_LcK9ZQ?t=60))
- Tower Defense score rewards damage percent and sailing speed and cooking speed. (Griffy 2023-04-30, [jEG9tXylVb8 00:03:36](https://youtu.be/jEG9tXylVb8?t=216))
- Utter Disrespect: buy a sailor and instantly sell it (Griffy 2023-04-03, [WsVRT090aPo 00:02:31](https://youtu.be/WsVRT090aPo?t=151))
- Merit shop gives more XP for gaming sailing and divinity to progress faster (Griffy 2023-04-03, [WsVRT090aPo 00:01:00](https://youtu.be/WsVRT090aPo?t=60))
- Merit shop increases loot piles for sailing making artifacts a bit easier to get (Griffy 2023-04-03, [WsVRT090aPo 00:00:30](https://youtu.be/WsVRT090aPo?t=30))
- Tasks include distance sailing upgrading boats farming plants getting a bigger nugget and slab gaming (Griffy 2023-04-03, [WsVRT090aPo 00:00:30](https://youtu.be/WsVRT090aPo?t=30))
- Goharut blessing gives sailing speed; spending Gaming pixels on it is one of the best things for high-end Sailing. (Nocturne 2023-03-12, [Bjn41i64gKc 00:12:14](https://youtu.be/Bjn41i64gKc?t=734))
- Purrmep minor gives sailing speed; keep it linked until basically done with World 5. (Nocturne 2023-03-12, [Bjn41i64gKc 00:14:25](https://youtu.be/Bjn41i64gKc?t=865))
- Four gods give multipliers upgradable with resources and two Sailing artifacts boost Divinity gain significantly. (Nocturne 2023-03-12, [Bjn41i64gKc 00:04:48](https://youtu.be/Bjn41i64gKc?t=288))
- Arctis blessing gives more Divinity gain and is leveled using gold bars from Sailing. (Nocturne 2023-03-12, [Bjn41i64gKc 00:07:25](https://youtu.be/Bjn41i64gKc?t=445))
- Purrmep blessing gives sailing speed upgraded with coins and gets expensive at later levels. (Nocturne 2023-03-12, [Bjn41i64gKc 00:14:57](https://youtu.be/Bjn41i64gKc?t=897))
- Ashen Urn (Rocky Peaks) gives Divinity gain per class level of highest character; up to 400 with Ancient Form so about 4x. (Nocturne 2023-03-12, [Bjn41i64gKc 00:19:17](https://youtu.be/Bjn41i64gKc?t=1157))
- Jade Rock (Toxic Bay) gives 3% Divinity per 10 slab items after 500; he gets 180%. (Nocturne 2023-03-12, [Bjn41i64gKc 00:19:48](https://youtu.be/Bjn41i64gKc?t=1188))
- Ancient Form doubles Jade Rock so about 4-5x Divinity. (Nocturne 2023-03-12, [Bjn41i64gKc 00:19:48](https://youtu.be/Bjn41i64gKc?t=1188))
- Billcye Tri artifact unlocks the Divinity Post Office Box and gives more Divinity gains if you invest in the box. (Nocturne 2023-03-12, [Bjn41i64gKc 00:19:48](https://youtu.be/Bjn41i64gKc?t=1188))
- Post Office Divinity Box is unlocked by a Sailing artifact; gives Divinity EXP Divinity gain and a little Wisdom. (Nocturne 2023-03-12, [Bjn41i64gKc 00:18:13](https://youtu.be/Bjn41i64gKc?t=1093))
- These artifacts are late game (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:55](https://youtu.be/J8k9B2TfTxE?t=1015))
- Two Sailing artifacts benefit Gaming. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:23](https://youtu.be/J8k9B2TfTxE?t=983))
- Gummy Orb from Candied Island gives more Gaming Bits depending on Slab progress. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:55](https://youtu.be/J8k9B2TfTxE?t=1015))
- Weather Book from Cloudy Quay gives more Bits based on Gaming level. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:55](https://youtu.be/J8k9B2TfTxE?t=1015))
- Fungi Meadows island in sailing has the Fury Relic artifact: +25 max talent book level on first unlock and +50 total if ancient. (Griffy 2023-02-19, [Ix_O80Stxw8 00:03:04](https://youtu.be/Ix_O80Stxw8?t=184))
- Rare Chest Chance last and recommended only later in the game as it adds loot value. (Nocturne 2023-02-17, [hcx5Dkb751E 00:07:59](https://youtu.be/hcx5Dkb751E?t=479))
- Click and drag a Captain from the Port Area to an island to start the journey and its timer. (Nocturne 2023-02-17, [hcx5Dkb751E 00:00:34](https://youtu.be/hcx5Dkb751E?t=34))
- Stick with one island until boats have enough speed to cover the distance in the minimum time. (Nocturne 2023-02-17, [hcx5Dkb751E 00:02:05](https://youtu.be/hcx5Dkb751E?t=125))
- Show Identity button displays boat numbers and captain letters on the map crew tab and docks. (Nocturne 2023-02-17, [hcx5Dkb751E 00:03:40](https://youtu.be/hcx5Dkb751E?t=220))
- Use the identity labels to decide if a boat's speed is high enough for a particular island. (Nocturne 2023-02-17, [hcx5Dkb751E 00:03:40](https://youtu.be/hcx5Dkb751E?t=220))
- To keep Wooden Chest minimum you should check the game every hour or two. (Nocturne 2023-02-17, [hcx5Dkb751E 00:04:10](https://youtu.be/hcx5Dkb751E?t=250))
- Return Ship button returns a selected ship to port to reset the journey or choose a new island. (Nocturne 2023-02-17, [hcx5Dkb751E 00:04:42](https://youtu.be/hcx5Dkb751E?t=282))
- Each Captain can have up to 2 bonuses; replace a Captain with only 1 bonus as soon as possible. (Nocturne 2023-02-17, [hcx5Dkb751E 00:06:23](https://youtu.be/hcx5Dkb751E?t=383))
- Boat Speed is first priority on Captains: speed is king and more trips mean more loot. (Nocturne 2023-02-17, [hcx5Dkb751E 00:06:53](https://youtu.be/hcx5Dkb751E?t=413))
- Loot Value is a very close second priority: more loot means more upgrades and more speed. (Nocturne 2023-02-17, [hcx5Dkb751E 00:07:25](https://youtu.be/hcx5Dkb751E?t=445))
- Artifact Find Chance is third priority but only have a few Captains with it. (Nocturne 2023-02-17, [hcx5Dkb751E 00:07:25](https://youtu.be/hcx5Dkb751E?t=445))
- Cloud Discover Rate is fourth: lets you unlock clouds faster then go back to Speed and Loot Captains. (Nocturne 2023-02-17, [hcx5Dkb751E 00:07:59](https://youtu.be/hcx5Dkb751E?t=479))
- Captains must be out of boats and walking on docks to be trashed. (Nocturne 2023-02-17, [hcx5Dkb751E 00:09:02](https://youtu.be/hcx5Dkb751E?t=542))
- Goal is an island whose distance the boat covers in the minimum time. (Nocturne 2023-02-17, [hcx5Dkb751E 00:10:40](https://youtu.be/hcx5Dkb751E?t=640))
- Find an island the boat can travel in under the minimum time. (Nocturne 2023-02-17, [hcx5Dkb751E 00:11:13](https://youtu.be/hcx5Dkb751E?t=673))
- You can switch which boat a Captain is in by selecting the boat and clicking the white box to remove them. (Nocturne 2023-02-17, [hcx5Dkb751E 00:13:24](https://youtu.be/hcx5Dkb751E?t=804))
- Rarer chests give more loot overall; if you can't check often Iron Chests give more value for AFK time. (Nocturne 2023-02-17, [hcx5Dkb751E 00:18:50](https://youtu.be/hcx5Dkb751E?t=1130))
- Open chests each day to collect treasure and hope for artifacts. (Nocturne 2023-02-17, [hcx5Dkb751E 00:19:21](https://youtu.be/hcx5Dkb751E?t=1161))
- The Trader is unlocked by the Emerald Relic found on Isolated Woods Island. (Nocturne 2023-02-17, [hcx5Dkb751E 00:19:54](https://youtu.be/hcx5Dkb751E?t=1194))
- Trader is a way to use leftover unneeded resources especially after leveling boats. (Nocturne 2023-02-17, [hcx5Dkb751E 00:20:56](https://youtu.be/hcx5Dkb751E?t=1256))
- Genie Lamp gives more Loot Value per Sailing Level; unlock it as soon as possible. (Nocturne 2023-02-17, [hcx5Dkb751E 00:21:27](https://youtu.be/hcx5Dkb751E?t=1287))
- Don't worry about Genie Lamp Ancient Form early but at least unlock the base form. (Nocturne 2023-02-17, [hcx5Dkb751E 00:21:27](https://youtu.be/hcx5Dkb751E?t=1287))
- Travel distances get insane at later islands so speed matters even more. (Nocturne 2023-02-17, [hcx5Dkb751E 00:02:35](https://youtu.be/hcx5Dkb751E?t=155))
- Keep Minimum Chest on Wooden Chest as much as possible. (Nocturne 2023-02-17, [hcx5Dkb751E 00:04:10](https://youtu.be/hcx5Dkb751E?t=250))
- If you cannot check often move the minimum chest up to Iron Chest or higher if checking every couple days. (Nocturne 2023-02-17, [hcx5Dkb751E 00:04:42](https://youtu.be/hcx5Dkb751E?t=282))
- Ideal Captains have Speed and Loot Value to maximize benefit. (Nocturne 2023-02-17, [hcx5Dkb751E 00:08:31](https://youtu.be/hcx5Dkb751E?t=511))
- Later boats need rare resources harder to obtain so you spend more time on particular islands. (Nocturne 2023-02-17, [hcx5Dkb751E 00:17:47](https://youtu.be/hcx5Dkb751E?t=1067))
- Without enough speed it takes much longer to gain loot which slows overall progression. (Nocturne 2023-02-17, [hcx5Dkb751E 00:02:05](https://youtu.be/hcx5Dkb751E?t=125))
- Do not go to clouds without enough speed or you waste time going back and forth. (Nocturne 2023-02-17, [hcx5Dkb751E 00:03:08](https://youtu.be/hcx5Dkb751E?t=188))
- Returning a ship cancels the journey at any point and you gain no loot from it. (Nocturne 2023-02-17, [hcx5Dkb751E 00:04:42](https://youtu.be/hcx5Dkb751E?t=282))
- A higher tier is not necessarily better since tier roll is separate from value rolls. (Nocturne 2023-02-17, [hcx5Dkb751E 00:05:53](https://youtu.be/hcx5Dkb751E?t=353))
- Even a Tier 6 Captain can be worse than a Tier 1 Captain. (Nocturne 2023-02-17, [hcx5Dkb751E 00:06:23](https://youtu.be/hcx5Dkb751E?t=383))
- Do not invest heavily in Artifact Find Chance since it's not needed once all artifacts are found. (Nocturne 2023-02-17, [hcx5Dkb751E 00:07:59](https://youtu.be/hcx5Dkb751E?t=479))
- Trashing deletes the Captain and you must hire a replacement so be careful. (Nocturne 2023-02-17, [hcx5Dkb751E 00:09:02](https://youtu.be/hcx5Dkb751E?t=542))
- Unlocking later-level Captains costs lots of gold and each needs a boat with different resources. (Nocturne 2023-02-17, [hcx5Dkb751E 00:09:36](https://youtu.be/hcx5Dkb751E?t=576))
- Exception to sticking with an island: going to a specific island for a specific artifact. (Nocturne 2023-02-17, [hcx5Dkb751E 00:02:05](https://youtu.be/hcx5Dkb751E?t=125))
- Third choice with Loot and Artifact Find low rolls is a trash Captain. (Nocturne 2023-02-17, [hcx5Dkb751E 00:16:08](https://youtu.be/hcx5Dkb751E?t=968))
- Example tier 3 Captain: 9% Boat Speed (max 18) and 21% Cloud Discover (max 31). (Nocturne 2023-02-17, [hcx5Dkb751E 00:15:01](https://youtu.be/hcx5Dkb751E?t=901))
- Tier 5 Captain with 34% Loot Value (max 55) and Rare Chest up to 22% is a good roll. (Nocturne 2023-02-17, [hcx5Dkb751E 00:16:08](https://youtu.be/hcx5Dkb751E?t=968))
- Avoid the Tier 2 Captain with poor rolls and 2x Cloud Discover Rate as you need speed to reach clouds. (Nocturne 2023-02-17, [hcx5Dkb751E 00:15:35](https://youtu.be/hcx5Dkb751E?t=935))
- Play Siege Breaker actively to get more Plunderous Mob kills; benefit applies to all characters. (Nocturne 2023-02-17, [hcx5Dkb751E 00:27:42](https://youtu.be/hcx5Dkb751E?t=1662))
- Leveling Siege Breaker and keeping these talents active greatly increases Sailing gains. (Nocturne 2023-02-17, [hcx5Dkb751E 00:28:16](https://youtu.be/hcx5Dkb751E?t=1696))
- The 4 Sailing talents must be on the Active talent preset not a secondary preset. (Nocturne 2023-02-17, [hcx5Dkb751E 00:27:42](https://youtu.be/hcx5Dkb751E?t=1662))
- The Port Area holds all Captains with their boats until you choose an island. (Nocturne 2023-02-17, [hcx5Dkb751E 00:00:34](https://youtu.be/hcx5Dkb751E?t=34))
- Travel is one-way: 25 meters to the island and 25 back. (Nocturne 2023-02-17, [hcx5Dkb751E 00:01:04](https://youtu.be/hcx5Dkb751E?t=64))
- Minimum time requirement is 105 minutes each way or 210 minutes for the round trip. (Nocturne 2023-02-17, [hcx5Dkb751E 00:01:04](https://youtu.be/hcx5Dkb751E?t=64))
- Selecting an island shows its name and the resource you gain from it. (Nocturne 2023-02-17, [hcx5Dkb751E 00:01:04](https://youtu.be/hcx5Dkb751E?t=64))
- Artifacts have 3 stages: black box (not found) and green check (first bonus unlocked). (Nocturne 2023-02-17, [hcx5Dkb751E 00:01:34](https://youtu.be/hcx5Dkb751E?t=94))
- Ancient Form is about 100x rarer than base form so may take many trips. (Nocturne 2023-02-17, [hcx5Dkb751E 00:01:34](https://youtu.be/hcx5Dkb751E?t=94))
- Yellow check mark is the Ancient Form and unlocks the secondary bonus. (Nocturne 2023-02-17, [hcx5Dkb751E 00:01:34](https://youtu.be/hcx5Dkb751E?t=94))
- Each island has a different travel distance. (Nocturne 2023-02-17, [hcx5Dkb751E 00:02:05](https://youtu.be/hcx5Dkb751E?t=125))
- Clouds have the same travel distance as the island so travel takes the same time. (Nocturne 2023-02-17, [hcx5Dkb751E 00:03:08](https://youtu.be/hcx5Dkb751E?t=188))
- There are six Captain tiers (white red bandana tier 1; pink tier 2; blue tier 4). (Nocturne 2023-02-17, [hcx5Dkb751E 00:05:17](https://youtu.be/hcx5Dkb751E?t=317))
- Tiers only raise the maximum value of bonuses not the minimum. (Nocturne 2023-02-17, [hcx5Dkb751E 00:05:17](https://youtu.be/hcx5Dkb751E?t=317))
- Tier 1 boat speed is 1-4% while tier 2 is 1-11%. (Nocturne 2023-02-17, [hcx5Dkb751E 00:05:53](https://youtu.be/hcx5Dkb751E?t=353))
- Five bonuses: Boat Speed (green icon) Loot Value Artifact Find Chance Cloud Discover Rate and Rare Chest Chance. (Nocturne 2023-02-17, [hcx5Dkb751E 00:06:23](https://youtu.be/hcx5Dkb751E?t=383))
- Rare Chests give more loot in general so Rare Chest Chance is useful at any point but not early focus. (Nocturne 2023-02-17, [hcx5Dkb751E 00:08:31](https://youtu.be/hcx5Dkb751E?t=511))
- Captain level is a multiplier for its bonuses. (Nocturne 2023-02-17, [hcx5Dkb751E 00:09:02](https://youtu.be/hcx5Dkb751E?t=542))
- Example: level 1 gives 15% Rare Chest Chance and level 2 gives 30%. (Nocturne 2023-02-17, [hcx5Dkb751E 00:09:36](https://youtu.be/hcx5Dkb751E?t=576))
- Boats tab Loot Value includes boat and captain values; the game does the math. (Nocturne 2023-02-17, [hcx5Dkb751E 00:10:08](https://youtu.be/hcx5Dkb751E?t=608))
- Loot Value is a multiplier for loot from each treasure chest the boat brings back. (Nocturne 2023-02-17, [hcx5Dkb751E 00:10:08](https://youtu.be/hcx5Dkb751E?t=608))
- At this speed he gets a treasure chest in a little under four hours. (Nocturne 2023-02-17, [hcx5Dkb751E 00:10:40](https://youtu.be/hcx5Dkb751E?t=640))
- An island taking 5 hours each way means a 10 hour round trip per chest. (Nocturne 2023-02-17, [hcx5Dkb751E 00:11:13](https://youtu.be/hcx5Dkb751E?t=673))
- Artifact Odds Chance is a multiplier for artifact odds from chests that boat brings back. (Nocturne 2023-02-17, [hcx5Dkb751E 00:11:13](https://youtu.be/hcx5Dkb751E?t=673))
- Every boat has different loot and artifact multipliers. (Nocturne 2023-02-17, [hcx5Dkb751E 00:11:13](https://youtu.be/hcx5Dkb751E?t=673))
- Boat 1 requires gold to upgrade Loot and Speed. (Nocturne 2023-02-17, [hcx5Dkb751E 00:11:43](https://youtu.be/hcx5Dkb751E?t=703))
- Boat 2 requires gold for Loot and Safari Fruits for Speed. (Nocturne 2023-02-17, [hcx5Dkb751E 00:11:43](https://youtu.be/hcx5Dkb751E?t=703))
- Every 8 upgrade levels gives a large stat jump (about 5000 loot vs 200 per normal upgrade). (Nocturne 2023-02-17, [hcx5Dkb751E 00:12:52](https://youtu.be/hcx5Dkb751E?t=772))
- Break points are separate for Loot and Speed. (Nocturne 2023-02-17, [hcx5Dkb751E 00:12:52](https://youtu.be/hcx5Dkb751E?t=772))
- You need 8 individual levels in a stat to reach its break point; 3 Loot and 5 Speed won't combine. (Nocturne 2023-02-17, [hcx5Dkb751E 00:13:24](https://youtu.be/hcx5Dkb751E?t=804))
- One speed upgrade gave about 30000 speed versus 2000 normally for similar resources. (Nocturne 2023-02-17, [hcx5Dkb751E 00:13:24](https://youtu.be/hcx5Dkb751E?t=804))
- Captain recruitment area resets each daily reset and should be checked regularly for the best Captains. (Nocturne 2023-02-17, [hcx5Dkb751E 00:13:56](https://youtu.be/hcx5Dkb751E?t=836))
- Pillars unlock by level: 1 at first then level 15 25 and 35 for the second third and fourth. (Nocturne 2023-02-17, [hcx5Dkb751E 00:14:27](https://youtu.be/hcx5Dkb751E?t=867))
- Captain tier is completely random from 0 to 6. (Nocturne 2023-02-17, [hcx5Dkb751E 00:14:27](https://youtu.be/hcx5Dkb751E?t=867))
- Captain traits are random; any of 5 choices can be in either slot. (Nocturne 2023-02-17, [hcx5Dkb751E 00:14:27](https://youtu.be/hcx5Dkb751E?t=867))
- Trait values are random so good Captains need RNG. (Nocturne 2023-02-17, [hcx5Dkb751E 00:15:01](https://youtu.be/hcx5Dkb751E?t=901))
- Hire cost is a set amount of gold; higher tier costs more. (Nocturne 2023-02-17, [hcx5Dkb751E 00:15:01](https://youtu.be/hcx5Dkb751E?t=901))
- He prefers Speed over Loot and Rare Chest so won't waste gold on the good tier 5 Captain. (Nocturne 2023-02-17, [hcx5Dkb751E 00:16:42](https://youtu.be/hcx5Dkb751E?t=1002))
- Loot Pile shows resources; gold bars come from any island and nearly any chest. (Nocturne 2023-02-17, [hcx5Dkb751E 00:16:42](https://youtu.be/hcx5Dkb751E?t=1002))
- Each island gives its own resource plus a chance at that island's rare resource. (Nocturne 2023-02-17, [hcx5Dkb751E 00:17:15](https://youtu.be/hcx5Dkb751E?t=1035))
- Miracle Chest is the highest and rare; you can buy 3 per day in the Gem Shop. (Nocturne 2023-02-17, [hcx5Dkb751E 00:17:47](https://youtu.be/hcx5Dkb751E?t=1067))
- Each chest tier gives another roll of resources: Wooden 1 roll and Iron 2 rolls. (Nocturne 2023-02-17, [hcx5Dkb751E 00:18:18](https://youtu.be/hcx5Dkb751E?t=1098))
- Example chest opening gave 2 gold piles and 3 resource piles. (Nocturne 2023-02-17, [hcx5Dkb751E 00:18:50](https://youtu.be/hcx5Dkb751E?t=1130))
- Lollipop Island chest had under 1% artifact chance; Iron gives 2 rolls and Gilded gives 3 rolls. (Nocturne 2023-02-17, [hcx5Dkb751E 00:19:21](https://youtu.be/hcx5Dkb751E?t=1161))
- The Trader lets you sell a random resource for gold; it needs specific amounts of a specific resource. (Nocturne 2023-02-17, [hcx5Dkb751E 00:19:54](https://youtu.be/hcx5Dkb751E?t=1194))
- Extra Trader gold lets you upgrade Boat 1 higher and unlock more pirate or boat slots. (Nocturne 2023-02-17, [hcx5Dkb751E 00:20:25](https://youtu.be/hcx5Dkb751E?t=1225))
- Relics give big benefits across the entire game and always apply once found. (Nocturne 2023-02-17, [hcx5Dkb751E 00:20:56](https://youtu.be/hcx5Dkb751E?t=1256))
- Ancient Form doubles Fauxory Tusk; he gains another 100% Artifact Find Chance. (Nocturne 2023-02-17, [hcx5Dkb751E 00:21:27](https://youtu.be/hcx5Dkb751E?t=1287))
- 10 AD Tablet gives Sailing Speed for every 10 items found after 500 in the Slab. (Nocturne 2023-02-17, [hcx5Dkb751E 00:21:57](https://youtu.be/hcx5Dkb751E?t=1317))
- Other artifact benefits include doubling Shrine bonuses and placing anywhere plus more Printer Samples and Post Office Boxes. (Nocturne 2023-02-17, [hcx5Dkb751E 00:21:57](https://youtu.be/hcx5Dkb751E?t=1317))
- Fury Relic gives more Max Talent Book Level at the Library which changes the game. (Nocturne 2023-02-17, [hcx5Dkb751E 00:22:29](https://youtu.be/hcx5Dkb751E?t=1349))
- Boat speed won't be needed eventually once all boats are level 300 or similar. (Nocturne 2023-02-17, [hcx5Dkb751E 00:08:31](https://youtu.be/hcx5Dkb751E?t=511))
- Nearly every trip gives a Wooden Chest depending on boat speed. (Nocturne 2023-02-17, [hcx5Dkb751E 00:04:10](https://youtu.be/hcx5Dkb751E?t=250))
- Gold is also needed for an Alchemy bubble and a Divinity Statue level up. (Nocturne 2023-02-17, [hcx5Dkb751E 00:20:25](https://youtu.be/hcx5Dkb751E?t=1225))
- Sailing is unlocked in World 5 and is fairly complicated. (Nocturne 2023-02-17, [hcx5Dkb751E 00:00:00](https://youtu.be/hcx5Dkb751E?t=0))
- The Trader is unlocked using an artifact. (Nocturne 2023-02-17, [hcx5Dkb751E 00:00:00](https://youtu.be/hcx5Dkb751E?t=0))
- Purrmep blessing gives about 3% Sailing Speed per level and only needs coins to level. (Nocturne 2023-02-17, [hcx5Dkb751E 00:26:09](https://youtu.be/hcx5Dkb751E?t=1569))
- Newly updated Siege Breaker has 4 new Sailing talents; first is Unending Loot Search. (Nocturne 2023-02-17, [hcx5Dkb751E 00:26:09](https://youtu.be/hcx5Dkb751E?t=1569))
- Unending Loot Search lets chests in the Loot Pile be upgraded. (Nocturne 2023-02-17, [hcx5Dkb751E 00:26:09](https://youtu.be/hcx5Dkb751E?t=1569))
- Unending Loot Search does not add chests but replaces a Wooden Chest with a better one brought back. (Nocturne 2023-02-17, [hcx5Dkb751E 00:26:40](https://youtu.be/hcx5Dkb751E?t=1600))
- Unending Loot Search gives about 35% more chest loot at 100 points. (Nocturne 2023-02-17, [hcx5Dkb751E 00:26:40](https://youtu.be/hcx5Dkb751E?t=1600))
- Expertly Sailed gives more Sailing EXP to all characters though Sailing is a shared level. (Nocturne 2023-02-17, [hcx5Dkb751E 00:26:40](https://youtu.be/hcx5Dkb751E?t=1600))
- More Sailing level raises artifact values based on Sailing Level. (Nocturne 2023-02-17, [hcx5Dkb751E 00:27:12](https://youtu.be/hcx5Dkb751E?t=1632))
- Captain Peptalk gives more Captain EXP so Captains level faster for more multiplier on bonuses. (Nocturne 2023-02-17, [hcx5Dkb751E 00:27:12](https://youtu.be/hcx5Dkb751E?t=1632))
- Archlord of the Pirates gives more EXP and Drop Rate per power of 10 kills of Plunderous Mobs. (Nocturne 2023-02-17, [hcx5Dkb751E 00:27:12](https://youtu.be/hcx5Dkb751E?t=1632))
- Plunderous Mobs come from using the Pirate Flag. (Nocturne 2023-02-17, [hcx5Dkb751E 00:27:12](https://youtu.be/hcx5Dkb751E?t=1632))
- Siege Breaker has a Family Bonus giving faster minimum boat travel time. (Nocturne 2023-02-17, [hcx5Dkb751E 00:27:42](https://youtu.be/hcx5Dkb751E?t=1662))
- Base minimum is 2 hours; his Siege Breaker has 12.4% faster giving 105 minutes versus 120. (Nocturne 2023-02-17, [hcx5Dkb751E 00:28:16](https://youtu.be/hcx5Dkb751E?t=1696))
- Ignore Boats 2 3 and 4 until much later. (Nocturne 2023-02-17, [hcx5Dkb751E 00:11:43](https://youtu.be/hcx5Dkb751E?t=703))
- Spend all gold on Boat 1 for best value. (Nocturne 2023-02-17, [hcx5Dkb751E 00:12:19](https://youtu.be/hcx5Dkb751E?t=739))
- Example: Cloud 10 would take about a day one way and 2 days for one unit of progress; weeks to unlock. (Nocturne 2023-02-17, [hcx5Dkb751E 00:03:08](https://youtu.be/hcx5Dkb751E?t=188))
- Spending gold too early on Captains when you can't upgrade boats is a waste. (Nocturne 2023-02-17, [hcx5Dkb751E 00:10:08](https://youtu.be/hcx5Dkb751E?t=608))
- Unlock the Golden Statue with a few Dementia Coin to make the statue benefit account wide. (Nocturne 2023-02-17, [hcx5Dkb751E 00:22:59](https://youtu.be/hcx5Dkb751E?t=1379))
- Stay on Beginner Islands until speed can make the Beachy Coast round trip in about four hours instead of days. (Nocturne 2023-02-17, [hcx5Dkb751E 00:02:35](https://youtu.be/hcx5Dkb751E?t=155))
- Spend Safari Fruits on Boat 5 Loot Value upgrades. (Nocturne 2023-02-17, [hcx5Dkb751E 00:12:19](https://youtu.be/hcx5Dkb751E?t=739))
- From Boat 6 you need rare resources to upgrade Speed; boats 6 7 8 and 9 need rare resources 6 7 8 and 9. (Nocturne 2023-02-17, [hcx5Dkb751E 00:17:15](https://youtu.be/hcx5Dkb751E?t=1035))
- Sailboat Stamp bonus is doubled by the Laboratory bonus in World 4. (Nocturne 2023-02-17, [hcx5Dkb751E 00:22:59](https://youtu.be/hcx5Dkb751E?t=1379))
- Popped Corn dinner menu gives 2% Sailing Speed per plate level. (Nocturne 2023-02-17, [hcx5Dkb751E 00:25:04](https://youtu.be/hcx5Dkb751E?t=1504))
- His boat travels about 200000 meters per hour; for the 300000 meter minimum distance it takes under 2 hours. (Nocturne 2023-02-17, [hcx5Dkb751E 00:10:40](https://youtu.be/hcx5Dkb751E?t=640))
- Early game it may take several days to hire enough Captains. (Nocturne 2023-02-17, [hcx5Dkb751E 00:13:56](https://youtu.be/hcx5Dkb751E?t=836))
- Fauxory Tusk is found relatively early and gives Artifact Find Chance per Sailing Level. (Nocturne 2023-02-17, [hcx5Dkb751E 00:20:56](https://youtu.be/hcx5Dkb751E?t=1256))
- Sailboat Stamp in World 1 gives Sailing Speed. (Nocturne 2023-02-17, [hcx5Dkb751E 00:22:29](https://youtu.be/hcx5Dkb751E?t=1349))
- World 1 Statue bonuses give a small Sailing Speed bump. (Nocturne 2023-02-17, [hcx5Dkb751E 00:22:59](https://youtu.be/hcx5Dkb751E?t=1379))
- Boaty Bubble gives flat Sailing Speed at a good rate but costs many Gaming Pixels. (Nocturne 2023-02-17, [hcx5Dkb751E 00:24:01](https://youtu.be/hcx5Dkb751E?t=1441))
- OJ Jooce vial gives Sailing Speed and is doubled by the Lab bonus; cheap and good. (Nocturne 2023-02-17, [hcx5Dkb751E 00:24:01](https://youtu.be/hcx5Dkb751E?t=1441))
- Hampter Drippy vial gives more Sailing EXP but Hampters are rare drops. (Nocturne 2023-02-17, [hcx5Dkb751E 00:24:32](https://youtu.be/hcx5Dkb751E?t=1472))
- An artifact unlocks a new Post Office crate giving AFK counts for Sailing and minor bonuses. (Nocturne 2023-02-17, [hcx5Dkb751E 00:24:32](https://youtu.be/hcx5Dkb751E?t=1472))
- You start with only Safari Island until you unlock Cloud 1 or 2. (Nocturne 2023-02-17, [hcx5Dkb751E 00:02:35](https://youtu.be/hcx5Dkb751E?t=155))
- Farm sailing with Siege Breaker and set chest rarity to minimum; it converts chests to higher tier if maxed and increases chest loot. (Griffy 2023-02-11, [iqh6BRIe2ao 00:04:06](https://youtu.be/iqh6BRIe2ao?t=246))
- Sailing was fixed so you can no longer get an abundance of chests. (Griffy 2023-01-31, [5rbPPdbqPc8 00:00:00](https://youtu.be/5rbPPdbqPc8?t=0))
- The sailing artifact will now actually have some use after the fix. (Griffy 2023-01-31, [5rbPPdbqPc8 00:00:00](https://youtu.be/5rbPPdbqPc8?t=0))
- Opening the menu can still produce the same effect and still needs fixing soon (Griffy 2023-01-20, [rIytBg7TX7w 00:03:03](https://youtu.be/rIytBg7TX7w?t=183))
- Ancient stake values were fixed for players far enough in World 5 sailing so you should see an increase in DPS (Griffy 2023-01-20, [rIytBg7TX7w 00:02:33](https://youtu.be/rIytBg7TX7w?t=153))
- Sailing was fixed so escaping the menu no longer stops sailing tracking progress to prevent capping on a chest (Griffy 2023-01-20, [rIytBg7TX7w 00:03:03](https://youtu.be/rIytBg7TX7w?t=183))
- Sailing bug fix: artifact chance rare chance sailing speed and loop value now work. (Griffy 2023-01-11, [6boPDHrTY7s 00:03:35](https://youtu.be/6boPDHrTY7s?t=215))
- The new skills slightly remind him of idle skilling and spelunking. (Griffy 2023-01-07, [bebWu_FrTEE 00:01:31](https://youtu.be/bebWu_FrTEE?t=91))
### 2022
- Luster ore comes with World 4 which is coming soon. (Griffy 2022-01-26, [CQ_nC42tw1o 00:08:10](https://youtu.be/CQ_nC42tw1o?t=490))
<!-- CLAIMS:END -->
