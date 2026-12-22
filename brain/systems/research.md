---
name: research
guide_written: 2026-12-22
description: Research: state, how it works, links, plan, today
---
# Research

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistotle
- Toolbox: world-7/research (guide L163)
- AutoReview: Research
- Planner: model/research.py
- Creator rows: 232
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Level Research and fill the grid by Pulse tiers (S first), find the other 21 observations"
coverage: sourced
ladder:
  - {tier: 1, target: "Optical Monocle 0 -> 1 (Pulse S)", source: "Pulse", date: "2026-09-02"}
  - {tier: 2, target: "Kaleidoscope 4 -> max (Pulse S)", source: "Pulse", date: "2026-09-02"}
  - {tier: 3, target: "Better Button 0 -> 1, Tiny Cogs up (Pulse A)", source: "Pulse", date: "2026-09-22"}
  - {tier: 4, target: "Observations 22 -> 43", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: 0, target: 1, eta_days: null}
check: {cadence: daily, who: "Autistotle", look_at: "daily rolls (9 left), grid points, research level 41"}
buffs:
  - {source: "Research AFK rate", world: 7, owned: true, now: "42.8%", next: null, owner: "Autistotle"}
triggers:
  - {when: "research level up (grid point)", then: "spend on next ladder rung"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Use the 9 daily rolls", stat: "observations", gain_pct: null, unblocks: [], source: "Toolbox", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Next grid point -> Optical Monocle", stat: "kaleidoscope", gain_pct: null, unblocks: [], source: "Pulse", active_min: 1, wait_hr: null, cost: null, urgent: false}
# W7 minis gate "Research ~10" in jobs.yaml is long done (Lv 41). Most grid squares show "Name" in lookup (parser gap).
```
<!-- GOAL:END -->

## How it works
- Grid letters are columns from A, numbers are 12 minus the row: K2 = grid index 210, Oresome Munchers.
- Each observation found adds 7.2% research EXP (See 'Em All), so the daily rolls compound.
- Placing two or three lenses on one observation and shapes over the grid is corgan's 24h plan, tournament off.

## What matters at each stage
- Here now: level 56, 0 free points. Next point = Oresome Munchers (Pulse DdftnHkzXko: 1.31x to 2.23x at his level). Over Menagerie Missionary (E4) = my read, because five characters are parked on Lunarite.
- Pulse keeps about 12 points unspent for new nodes (_wJJ9siUFLk 00:44:37). Zack keeps none. Revisit when a patch adds nodes.

## What to skip
- Research AFK Gains node (Pulse UcgdzLvBLMc 00:16:27).

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)

## Plan
- Live decision: `brain/review.yaml` (Research).

## Today (written by the decision layer each pull)

<!-- STAGES:START -->
```yaml
# T254 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: Research 55; grid points 85 earned, 85 spent, 0 free; Optical Monocle 3/4, Kaleidoscope 4/4, Better Button 0/3, Tiny Cogs 2/4; observations 24 of 43 found; 9 daily rolls left at save time
# FLAGS for spec review (ladder not changed): r1 passed (Optical Monocle 3 vs 1); r2 passed (Kaleidoscope 4/4, max); objective stale (Monocle 3, not 0); check line stale (Research 55, not 41)
stages:
  - {stage: "Early W7", label: "Optical Monocle 0 -> 1 (Pulse S)", note: "Ladder r1", source: "Pulse", date: "2026-09-02",
     drivers: [{name: "Optical Monocle level", data: "account.research.gridSquares.91.level", target: 1}]}
  - {stage: "Early W7", label: "Kaleidoscope 4 -> max (Pulse S)", note: "Ladder r2", source: "Pulse", date: "2026-09-02",
     drivers: [{name: "Kaleidoscope level", data: "account.research.gridSquares.72.level"}, {name: "Kaleidoscope max level", data: "account.research.gridSquares.72.maxLv"}]}
  - {stage: "Mid W7", label: "Better Button 0 -> 1, Tiny Cogs up (Pulse A)", note: "Ladder r3; next grid point goes to the next ladder rung", source: "Pulse", date: "2026-09-22",
     drivers: [{name: "Better Button level", data: "account.research.gridSquares.125.level", target: 1}, {name: "Tiny Cogs level", data: "account.research.gridSquares.89.level"}, {name: "Research level", data: "account.research.researchLevel"}, {name: "Grid points free", data: "account.research.gridPTSavailable"}]}
  - {stage: "Late W7", label: "Observations 22 -> 43", note: "Ladder r4; use the 9 daily rolls", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Observations found", data: "account.research.totalOccurrencesFound", target: 43}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (199, newest first)
### 2026
- First in trifecta of Lumi income packs, needed for deep menagerie progress: 2x Lumi per hour, 3 missions, 5 research points; $10; S tier. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Magni pet 25x sailing loot, 5x artifact find; plus version 100x sailing loot, 400x captain XP, 20x artifact find. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Includes research shape, brings Lumi per hour from 6x to 18x, palette black stars for prisma and exalt multi, plus one for line showcase; easy S tier, $35. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Research square K2 multiplies Ore Muncher EXP. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- New research grid K2 added. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- K2 upgraded once gives 1.31x; maxed gives 2.23x; after moving shapes it is 2.48x more XP. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- K2 is the most southern research square so far; all mining and munchers earn more XP for rank up. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- He moves the yellow shape down and maybe rotates it, because he may not need divine design bonus. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- More mining upgrades and boosts are coming to research and other features very soon. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Clicking Fisher reset too often without stacking extra points from Fisher investing or tar pit cannot be undone and permanently weakens bonuses (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- XP for research skill is pretty powerful; could afford a few more points. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Research has slowed again after the large boost from the Halloween event. (Pulse 2026-11-15, [hSzyEAfqjMM 00:06:42](https://youtu.be/hSzyEAfqjMM?t=402))
- He postpones rearranging Research to push level 110 for another shape because he sees little immediate purpose. (Pulse 2026-11-15, [hSzyEAfqjMM 00:06:57](https://youtu.be/hSzyEAfqjMM?t=417))
- Research boost is a good place and could be pushed to about a million. (Pulse 2026-11-12, [6sAjlzBW2sk 00:14:21](https://youtu.be/6sAjlzBW2sk?t=861))
- Keep current or peripheral studying on the lamp node to get extra lamp wishes daily (Pulse 2026-11-09, [HBSm_S8tUEY 00:09:44](https://youtu.be/HBSm_S8tUEY?t=584))
- Spin on the Halloween event: strongest non-drop-rate name tag in a long time; about 550% multiplicative research gains; he sees it as necessary. (Pulse 2026-11-07, [pj3l9w3oOp8 00:01:02](https://youtu.be/pj3l9w3oOp8?t=62))
- Buying event spins with gems is worth it even for free to play; name tag is a true research multiplier worth about 20 research levels; AI advice disagreed. (Pulse 2026-11-07, [pj3l9w3oOp8 00:02:35](https://youtu.be/pj3l9w3oOp8?t=155))
- With more unlock slots and the full board unlocked triple mitochondria would likely be best; he has nine plasmids. (Pulse 2026-11-03, [wXzGcf67gmc 00:07:09](https://youtu.be/wXzGcf67gmc?t=429))
- In general you want triplets of grid items (organelle cells) but testing showed two mitochondria beat three due to extra damage from amoebas. (Pulse 2026-11-03, [wXzGcf67gmc 00:07:09](https://youtu.be/wXzGcf67gmc?t=429))
- Since research level is shared across characters you basically just need to reach level 91 with 11 characters (Pulse 2026-11-01, [7EkdEAkWYng 00:01:34](https://youtu.be/7EkdEAkWYng?t=94))
- Research AFK gains node is weak since online play gives 100%, though it matters offline or after desync; still weaker than other nodes, 1% not worth a point. (Pulse 2026-11-01, [UcgdzLvBLMc 00:16:27](https://youtu.be/UcgdzLvBLMc?t=987))
- Fixed eclectic sigils not giving proper damage bonus based on research grid H6 (Pulse 2026-11-01, [7EkdEAkWYng 00:05:08](https://youtu.be/7EkdEAkWYng?t=308))
- Research skill mastery added to the Rift with seven unique research bonuses as account research level rises toward 1000 (Pulse 2026-11-01, [7EkdEAkWYng 00:01:34](https://youtu.be/7EkdEAkWYng?t=94))
- Rift task is tied to a research mastery node whose reward is not in the patch notes and unknown to him. (Pulse 2026-11-01, [UcgdzLvBLMc 00:06:43](https://youtu.be/UcgdzLvBLMc?t=403))
- Skill mastery research nodes give minimum roll for observations (can't roll a 1), research EXP, research multiplier and max roll for observations. (Pulse 2026-11-01, [UcgdzLvBLMc 00:14:55](https://youtu.be/UcgdzLvBLMc?t=895))
- Strongly recommend spinning on this event for the name tag; without it you fall far behind on research. (Pulse 2026-10-31, [_wJJ9siUFLk 00:43:05](https://youtu.be/_wJJ9siUFLk?t=2585))
- Hold onto about 12 research grid points at all times since recent updates needed 12 for jelly operator and 8 for menagerie. (Pulse 2026-10-31, [_wJJ9siUFLk 00:44:37](https://youtu.be/_wJJ9siUFLk?t=2677))
- Get at least one name tag as it is effectively a true multiplier further multiplied by gallery. (Pulse 2026-10-31, [_wJJ9siUFLk 00:45:38](https://youtu.be/_wJJ9siUFLk?t=2738))
- Min-max by adjusting shapes in research (bottom three) before jelly runs; it is finicky. (Pulse 2026-10-31, [_wJJ9siUFLk 00:19:26](https://youtu.be/_wJJ9siUFLk?t=1166))
- The war to carry weight multiplier was bugged at 1.075 and is now fixed to show the correct value; it is a strong true multiplier. (Pulse 2026-10-31, [_wJJ9siUFLk 00:46:08](https://youtu.be/_wJJ9siUFLk?t=2768))
- Research over 100 is easy to reach right now with the name tag; extra tags would make it even higher. (Pulse 2026-10-31, [_wJJ9siUFLk 00:43:36](https://youtu.be/_wJJ9siUFLk?t=2616))
- Halloween update brings huge research buffs through the pay-to-win spinner; players who engage get an insurmountable lead in research going forward. (Pulse 2026-10-28, [PWk2JH4H7MU 00:00:00](https://youtu.be/PWk2JH4H7MU?t=0))
- Those sources push you toward 1 million Lumi per hour; he is at 1.5 million. (Pulse 2026-10-23, [kbgSJRuGMRE 00:09:11](https://youtu.be/kbgSJRuGMRE?t=551))
- Cooking speed multipliers have nothing to do with Lumi gains; AI answer was wrong. (Pulse 2026-10-23, [kbgSJRuGMRE 00:09:42](https://youtu.be/kbgSJRuGMRE?t=582))
- Kilroy research bonus was fixed; it was always a multiplier but about 10x worse than intended; name tag is also a true multiplier. (Pulse 2026-10-23, [kbgSJRuGMRE 00:13:46](https://youtu.be/kbgSJRuGMRE?t=826))
- Lumi gain sources are scattered across game; low Lumi usually means missing additive sources. (Pulse 2026-10-23, [kbgSJRuGMRE 00:08:10](https://youtu.be/kbgSJRuGMRE?t=490))
- Low Lumi isn't solved by reaching the map; depends on overall account strength additive sources and research with big shape. (Pulse 2026-10-23, [kbgSJRuGMRE 00:14:17](https://youtu.be/kbgSJRuGMRE?t=857))
- Recommends pushing deeper into research because the Lumi multiplier scales harder than expected. (Pulse 2026-10-21, [WBhBkFer4bc 00:03:05](https://youtu.be/WBhBkFer4bc?t=185))
- Imperial power pack gives 3x Lumi gains multiplying previous 2x for 6x; doublers alone make it worth it for research mini games. (Pulse 2026-10-21, [FUL6l5QCWq4 00:03:05](https://youtu.be/FUL6l5QCWq4?t=185))
- Research EXP boost is a strong cheap multiplier; level 35 gives 4.5x; about 110 billion currently or ~300 billion on gain setup. (Pulse 2026-10-21, [WBhBkFer4bc 00:02:04](https://youtu.be/WBhBkFer4bc?t=124))
- Research EXP lets you buy nodes E4 (extra Menagerie missions and hourly Lumi) and F4 (baby menagerie Lumi multiplier). (Pulse 2026-10-21, [WBhBkFer4bc 00:02:35](https://youtu.be/WBhBkFer4bc?t=155))
- F4 Lumi multiplier is multiplied by rotated square shape past research level 90; it was what held him back from million range. (Pulse 2026-10-21, [WBhBkFer4bc 00:03:05](https://youtu.be/WBhBkFer4bc?t=185))
- New name tag gives 100% research EXP per tag but appears to give 5-7x research gain; he jumped from level 92 to 95 (Pulse 2026-10-21, [zGmPm34UJzs 00:13:10](https://youtu.be/zGmPm34UJzs?t=790))
- Pack includes a research shape (moon shape) which otherwise only comes from events; also gems. (Pulse 2026-10-21, [FUL6l5QCWq4 00:04:07](https://youtu.be/FUL6l5QCWq4?t=247))
- If you unlock jellyfish through the research node you can still access it but cannot interact with the other jellies. (Griffy 2026-10-20, [twitch2906229533 00:15:00](https://youtu.be/twitch2906229533?t=900))
- Research E4 node gives extra lumi gains and extra missions which is a big blocker; pay-to-win pack gives about five more (Pulse 2026-10-16, [NEQ-qRLEfC4 00:08:45](https://youtu.be/NEQ-qRLEfC4?t=525))
- F4 is a pretty good direct multiplier to lumi gains (Pulse 2026-10-16, [NEQ-qRLEfC4 00:08:45](https://youtu.be/NEQ-qRLEfC4?t=525))
- 25 upgradeable menagerie bonuses include research EXP gain multi and gaming pellets and exotic market doublers and forge speed multi (Pulse 2026-10-16, [NEQ-qRLEfC4 00:01:01](https://youtu.be/NEQ-qRLEfC4?t=61))
- Two new research grid upgrades E4 and F4 added (Pulse 2026-10-16, [NEQ-qRLEfC4 00:02:33](https://youtu.be/NEQ-qRLEfC4?t=153))
- Research notes and the baby menagerie are good for Lumi gains (Pulse 2026-10-16, [wL0qRyP7GGU 00:08:43](https://youtu.be/wL0qRyP7GGU?t=523))
- Have E4 maxed before investing in the menagerie since it adds Lumi gains and more missions (Pulse 2026-10-16, [wL0qRyP7GGU 00:08:43](https://youtu.be/wL0qRyP7GGU?t=523))
- Research doublers cover minehead, sushi station and jelly operator. For minehead, numbers, grid expansion, better numbers and base damage one and two are strong. (Pulse 2026-10-14, [NlppEKJNCZM 00:21:53](https://youtu.be/NlppEKJNCZM?t=1313))
- Five new doublers: summoning doublers, black stars for gaming pellets, organic labels for exotic market, and one for each research game. (Pulse 2026-10-14, [NlppEKJNCZM 00:01:31](https://youtu.be/NlppEKJNCZM?t=91))
- A possible bug exposes a World 7 research observation before it is relevant; he considers it unnecessary now. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:38:47](https://youtu.be/N5yJ4-tZLbY?t=2327))
- Players told to keep one point for the research update actually needed 12 and some 20 since nodes were in the corner; always keep more than you think. (Pulse 2026-09-25, [UrAwekQpjOE 00:51:38](https://youtu.be/UrAwekQpjOE?t=3098))
- G3 extra attempts per day (up to plus four) is S tier (Pulse 2026-09-22, [s5M5dcdwXc4 00:00:31](https://youtu.be/s5M5dcdwXc4?t=31))
- G3 is necessary to progress this time-gated mechanic in reasonable time; acts as a hard multiplier on blood cell gain per day (Pulse 2026-09-22, [s5M5dcdwXc4 00:01:34](https://youtu.be/s5M5dcdwXc4?t=94))
- F3 is better than H3 because more damage equals more blood cells and also helps progress further (Pulse 2026-09-22, [s5M5dcdwXc4 00:01:03](https://youtu.be/s5M5dcdwXc4?t=63))
- Right side is bad around or past Apple; hard to unbreak, though the two-by-two is least grief pre-Apple as it lets you place an immunoid (Pulse 2026-09-22, [s5M5dcdwXc4 00:06:11](https://youtu.be/s5M5dcdwXc4?t=371))
- If starting, go left side not right side because the right side is bait; take the five-slot nodes first (Pulse 2026-09-22, [s5M5dcdwXc4 00:05:39](https://youtu.be/s5M5dcdwXc4?t=339))
- Get the entire left column then keep going left to right (Pulse 2026-09-22, [s5M5dcdwXc4 00:06:42](https://youtu.be/s5M5dcdwXc4?t=402))
- Research is a World 7 mechanic. (Griffy 2026-09-21, [KHuU392EW-4 00:43:31](https://youtu.be/KHuU392EW-4?t=2611))
- World 7 tasks and the merit shop give research points; finish them if short. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Jelly operator is free for everybody for the first week after the update; afterwards the research point must be spent to keep access. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Research node H3 jelly operator linguistics unlocks the jelly operator mechanic. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Jelly operator linguistics also gives 1.12x blood cell gain. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Daily operating procedure research gives more daily chances to do jelly operator. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Cellular warfare at F3 multiplies cell damage by 1.06x (per level; he has one point invested). (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Vertebra gives flat research points which can be refunded back after some investment. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- A bonus grants 1.4x insight for resource activation to help if still struggling with research. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Research upgrade daily operating procedure gives plus one operation at the start of every day (Pulse 2026-09-18, [1r5m4CvmZ-0 00:01:01](https://youtu.be/1r5m4CvmZ-0?t=61))
- Research upgrade gives more blood cells from operations; blood cells appear to be the currency (Pulse 2026-09-18, [1r5m4CvmZ-0 00:00:30](https://youtu.be/1r5m4CvmZ-0?t=30))
- Cellular warfare research upgrade multiplies all cell damage dealt during operations (Pulse 2026-09-18, [1r5m4CvmZ-0 00:01:01](https://youtu.be/1r5m4CvmZ-0?t=61))
- Jelly bonuses include extra cooking mastery points an extra research point royal guardian bonuses and Monles extra insight (Pulse 2026-09-18, [Clh4jktUs48 00:06:06](https://youtu.be/Clh4jktUs48?t=366))
- Before merit starts: prep K5 research grid cost reduction. (Pulse 2026-09-09, [0XY_KZpRW6s 00:01:02](https://youtu.be/0XY_KZpRW6s?t=62))
- Research K5 masterclass cost reduction lowers OG masterclass upgrade costs for DB, Windwalker and AC, reducing every day. True cap is about 100% with diminishing returns; he has 98%. (Pulse 2026-09-09, [qJbJAPXIlTo 00:08:48](https://youtu.be/qJbJAPXIlTo?t=528))
- Push Greater Education on nodes where you don't care about extra speed, like the center ones. Push Advanced Logistics on the edge nodes, since it's a true multi on collection rate. (Pulse 2026-09-09, [qJbJAPXIlTo 00:06:43](https://youtu.be/qJbJAPXIlTo?t=403))
- The description of research K5 got updated in the last patch. (Pulse 2026-09-09, [qJbJAPXIlTo 00:08:48](https://youtu.be/qJbJAPXIlTo?t=528))
- Get Expanded Barracks to level 2 or 3, after which it seems more efficient to invest in Advanced Logistics and Greater Education. (Pulse 2026-09-09, [qJbJAPXIlTo 00:06:43](https://youtu.be/qJbJAPXIlTo?t=403))
- In world 3 take Sheepy and Frostflake first, then Mammoth, then Quenchy. All four maps let you hit every node on the grid. (Pulse 2026-09-09, [qJbJAPXIlTo 00:05:39](https://youtu.be/qJbJAPXIlTo?t=339))
- Bargain is what everybody is racing for right now, and many people are getting it to level 10. (Pulse 2026-09-09, [qJbJAPXIlTo 00:06:10](https://youtu.be/qJbJAPXIlTo?t=370))
- Same approach applies to world 1 but most people care about world 2 and world 3 at this point. (Pulse 2026-09-09, [qJbJAPXIlTo 00:07:14](https://youtu.be/qJbJAPXIlTo?t=434))
- He finished all his glorifies and isn't sure that was wise; he should maybe have saved for Bargain and is now behind on it. (Pulse 2026-09-09, [qJbJAPXIlTo 00:06:10](https://youtu.be/qJbJAPXIlTo?t=370))
- Push Cabin four extra chapters now if you can reach 8 x 2.5 million on K4 with the Royal Guardian pit of pages talent. (Pulse 2026-09-07, [Cultyk6dIVA 00:12:15](https://youtu.be/Cultyk6dIVA?t=735))
- Fixed third outpost upgrade Greater Education so boost rank EXP gain gives full bonus. (Pulse 2026-09-05, [bZKz9GZQm9A 00:02:30](https://youtu.be/bZKz9GZQm9A?t=150))
- Fixed research K5 upgrade text to specify it only affects OG master classes; wording garbled. (Pulse 2026-09-05, [bZKz9GZQm9A 00:03:03](https://youtu.be/bZKz9GZQm9A?t=183))
- Research points and respawn merit upgrades give one per level. (Pulse 2026-09-05, [bZKz9GZQm9A 00:08:41](https://youtu.be/bZKz9GZQm9A?t=521))
- Research H10 true damage multi per sticker is really good; stickers come from world 6 farming. (Pulse 2026-09-04, [ofuB4YV8gkM 00:18:37](https://youtu.be/ofuB4YV8gkM?t=1117))
- Research grid minehead is a lot; push to about 250 for another 40 points. (Pulse 2026-09-04, [ofuB4YV8gkM 00:26:49](https://youtu.be/ofuB4YV8gkM?t=1609))
- Research is a primary way to push damage for emperor in late endgame. (Pulse 2026-09-04, [ofuB4YV8gkM 00:18:37](https://youtu.be/ofuB4YV8gkM?t=1117))
- Costs four points for only a ~50% increase on a niche mechanic; spend if spare points but much better upgrades exist. (Pulse 2026-09-02, [oRTdKQdYJv0 00:01:33](https://youtu.be/oRTdKQdYJv0?t=93))
- First point S tier; second A; third B; no need to go past two. He has two of three and rarely struggles with observations. (Pulse 2026-09-02, [oRTdKQdYJv0 00:02:34](https://youtu.be/oRTdKQdYJv0?t=154))
- At least one point in smart eye is super necessary because research points are limited and returns diminish. (Pulse 2026-09-02, [oRTdKQdYJv0 00:03:05](https://youtu.be/oRTdKQdYJv0?t=185))
- Kaleidoscope-boosting node M10 increases both eyes' effects; kaleidoscopes are super strong so max it out; easy S tier. (Pulse 2026-09-02, [oRTdKQdYJv0 00:07:10](https://youtu.be/oRTdKQdYJv0?t=430))
- J8 unlocks tiny cog board; tiny cogs are meta-warping so a single point is easy S tier; more points B tier. (Pulse 2026-09-02, [oRTdKQdYJv0 00:12:45](https://youtu.be/oRTdKQdYJv0?t=765))
- Design problem gives research XP per total observation level (he has 2295%); max it out as soon as you can. (Pulse 2026-09-02, [oRTdKQdYJv0 00:16:18](https://youtu.be/oRTdKQdYJv0?t=978))
- Insta skip is the only way through some button walls so mandatory for progression; S tier (maybe second point A). (Pulse 2026-09-02, [oRTdKQdYJv0 00:22:26](https://youtu.be/oRTdKQdYJv0?t=1346))
- No rush to invest: third salt strength unknown and you still can't level it; no reason to do it now. (Pulse 2026-09-02, [oRTdKQdYJv0 00:05:08](https://youtu.be/oRTdKQdYJv0?t=308))
- Glimbo cost reductions did not work retroactively so players who interacted early were punished. (Pulse 2026-09-02, [oRTdKQdYJv0 00:28:34](https://youtu.be/oRTdKQdYJv0?t=1714))
- Unlocking ranking is not as important as unlocking tiny cogs. (Pulse 2026-09-02, [oRTdKQdYJv0 00:19:21](https://youtu.be/oRTdKQdYJv0?t=1161))
- Updating research grid tier list because a new node was added and the meta has shifted since the last update months ago. (Pulse 2026-09-02, [oRTdKQdYJv0 00:00:00](https://youtu.be/oRTdKQdYJv0?t=0))
- Full updated research grid tier list posted on Discord. (Pulse 2026-09-02, [oRTdKQdYJv0 00:39:45](https://youtu.be/oRTdKQdYJv0?t=2385))
- L5 boosts ballooning power every day forever; he has 134.76x. (Pulse 2026-09-02, [oRTdKQdYJv0 00:30:34](https://youtu.be/oRTdKQdYJv0?t=1834))
- Sticker it to 'em unlocks a true damage multiplier that rises 3% per sticker found. (Pulse 2026-09-02, [oRTdKQdYJv0 00:03:37](https://youtu.be/oRTdKQdYJv0?t=217))
- Sharp eye raises max possible observation roll by +4 and gives 8% research XP. (Pulse 2026-09-02, [oRTdKQdYJv0 00:06:08](https://youtu.be/oRTdKQdYJv0?t=368))
- Equinox bar fill rate boosts are still rare in the game. (Pulse 2026-09-02, [oRTdKQdYJv0 00:11:13](https://youtu.be/oRTdKQdYJv0?t=673))
- Observationalistic gives +4 daily observation rolls plus research XP. (Pulse 2026-09-02, [oRTdKQdYJv0 00:13:15](https://youtu.be/oRTdKQdYJv0?t=795))
- Every week you get two insta uses for the button on the manta ray map to skip the current demand. (Pulse 2026-09-02, [oRTdKQdYJv0 00:22:26](https://youtu.be/oRTdKQdYJv0?t=1346))
- Risky strategy boosts mine head damage by a percent per talent revealed in a single turn; resets each turn. (Pulse 2026-09-02, [oRTdKQdYJv0 00:26:01](https://youtu.be/oRTdKQdYJv0?t=1561))
- J5 unlocks Glimbo trades and boosts coins dropped by monsters 1.22x. (Pulse 2026-09-02, [oRTdKQdYJv0 00:28:34](https://youtu.be/oRTdKQdYJv0?t=1714))
- Masterclass research reduces masterclass upgrade costs by 30% every day forever; his total reduction is 98.07%. (Pulse 2026-09-02, [oRTdKQdYJv0 00:29:34](https://youtu.be/oRTdKQdYJv0?t=1774))
- Regal mobs have 61% chance to give three kills for royal guardian orbs instead of two. (Pulse 2026-09-02, [oRTdKQdYJv0 00:38:45](https://youtu.be/oRTdKQdYJv0?t=2325))
- Smart eye raises minimum roll by +1 per failed roll (up to about 25 per rank) and resets on success; also gives research EXP. (Pulse 2026-09-02, [oRTdKQdYJv0 00:02:03](https://youtu.be/oRTdKQdYJv0?t=123))
- If you keep the game open it is not completely useless since desync XP is buffed by research AFK gains. (Pulse 2026-09-02, [oRTdKQdYJv0 00:10:12](https://youtu.be/oRTdKQdYJv0?t=612))
- Palatable ground gives pallet luck per king rat crown reclaimed; one-pointer. (Pulse 2026-09-02, [oRTdKQdYJv0 00:18:20](https://youtu.be/oRTdKQdYJv0?t=1100))
- Legendary yellow fever raises max level of certain yellow talent points by +3 and gives class XP multiplier. (Pulse 2026-09-02, [oRTdKQdYJv0 00:25:01](https://youtu.be/oRTdKQdYJv0?t=1501))
- M4 applies to both attire bonuses not just the first; may be a bug; buffs attire like Corsair bow for drop rate. (Pulse 2026-09-02, [oRTdKQdYJv0 00:34:38](https://youtu.be/oRTdKQdYJv0?t=2078))
- Multiplies cooking mastery EXP gain (unlocked at rift 61) by 5.61x and gives extra yellow meal point per grape. (Pulse 2026-09-02, [oRTdKQdYJv0 00:37:42](https://youtu.be/oRTdKQdYJv0?t=2262))
- Don't prioritize sharp eye at the start of your research journey since the points are wasted; take it later when needed. (Pulse 2026-09-02, [oRTdKQdYJv0 00:06:39](https://youtu.be/oRTdKQdYJv0?t=399))
- He maxed his artifacts without investing in the artifact find chance; it is a shortcut but other sources exist. (Pulse 2026-09-02, [oRTdKQdYJv0 00:17:50](https://youtu.be/oRTdKQdYJv0?t=1070))
- K7 boosts research EXP gain by 141%. (Pulse 2026-09-02, [oRTdKQdYJv0 00:20:24](https://youtu.be/oRTdKQdYJv0?t=1224))
- Invest in the regal-monster note when points are available; otherwise consider at least one point. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:11:25](https://youtu.be/IbKDBxBJRzQ?t=685))
- A Research note gives regal monsters a chance to award three orb kills instead of two. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:11:19](https://youtu.be/IbKDBxBJRzQ?t=679))
- Research K5 permanently reduces master-class upgrade costs; he shows ninety-eight-percent combined reduction from all sources. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:15:49](https://youtu.be/IbKDBxBJRzQ?t=949))
- Attire can only be acquired through paid packs so free-to-play players can skip this section. (Pulse 2026-08-02, [GLO-nvn_VcU 00:01:01](https://youtu.be/GLO-nvn_VcU?t=61))
- Research well-dressed nodes need the star or green square shape on; it multiplies the attire's top bonus. (Pulse 2026-08-02, [GLO-nvn_VcU 00:01:01](https://youtu.be/GLO-nvn_VcU?t=61))
- Well-dressed multiplier also multiplies the attire's bottom bonus even though it does not say so. (Pulse 2026-08-02, [GLO-nvn_VcU 00:01:01](https://youtu.be/GLO-nvn_VcU?t=61))
- Jellyfish grants 1.5-times research XP. (Griffy 2026-07-19, [8C9vFwK6bUg 00:29:42](https://youtu.be/8C9vFwK6bUg?t=1782))
- Neon Scale adds one research shape after research level twenty. (Griffy 2026-07-19, [8C9vFwK6bUg 00:30:42](https://youtu.be/8C9vFwK6bUg?t=1842))
- Pirate Deckhand multiplies every research-grid bonus by 1.15. (Griffy 2026-07-19, [8C9vFwK6bUg 00:31:15](https://youtu.be/8C9vFwK6bUg?t=1875))
- Riftstalker grants ten research points and 20% research AFK gains plus double research XP and one magnifier. (Griffy 2026-07-19, [8C9vFwK6bUg 00:36:22](https://youtu.be/8C9vFwK6bUg?t=2182))
- Only one Tiny Cogs level is necessary rather than maxing all four immediately. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:58:40](https://youtu.be/kD7KZ5zX6Ss?t=3520))
- Mass Research and Spelunking Research are good investments. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:59:10](https://youtu.be/kD7KZ5zX6Ss?t=3550))
- Game Design 101 and 102 are important missing upgrades. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:59:42](https://youtu.be/kD7KZ5zX6Ss?t=3582))
- Initially build flat research experience and multipliers then use Kaleidoscope bonuses to scale them. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:59:42](https://youtu.be/kD7KZ5zX6Ss?t=3582))
- Large Insight amounts across observations become the central late research-experience source. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:00:13](https://youtu.be/kD7KZ5zX6Ss?t=3613))
- At level forty equip duplicate notes such as two Kaleidoscopes or two Magnifying Glasses. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:00:13](https://youtu.be/kD7KZ5zX6Ss?t=3613))
- The displayed shape layout is not necessarily optimized and should not be copied blindly. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:00:13](https://youtu.be/kD7KZ5zX6Ss?t=3613))
- Avoid excessive Gaming Zuper investment and prioritize more Smart Eye levels. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:59:10](https://youtu.be/kD7KZ5zX6Ss?t=3550))
- Research is borderline a requirement before starting Eastwind shenanigans in Sushi. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- In toolbox go to your profile and hit copy for support (or raw data); the old data tab is gone. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Keep optimizer on reach level mode and set the target level (he uses 60). (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Ignore the timeline; follow the step-by-step optimization starting from the initial optimization. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Observation unlocks tab shows estimated requirements and rolls; toolbox gives the same info. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- If your target changes (e.g. level 65) rerun the optimizer with assume observation unlocks still unchecked. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- After data is processed look at the initial optimization and follow it accordingly; the main focus is running the optimizer. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- You only need the optimizer site and your data loaded in toolbox. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- That assume option presumes you get each next observation upon reaching the research level; a best-case assumption not useful for unlucky rollers. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- In the research optimizer, uncheck the option that assumes observations unlock right at their level. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Follow its first step for grid points, shapes and magnifiers, then return at the listed times. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Its observation unlock list shows which observation is best to roll for next. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Open the research optimizer URL and paste JSON with Ctrl+V then hit load; it shows the loaded JSON file when good. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Click run optimizer; extend ahead look window for insight break even is optional; it runs in parallel and is experimental. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Step one: in World 7 at research spend your points as the optimizer says; his two went to M8 and M4. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Step two: adjust shape placement as the optimizer says; he moved one shape up to overlap the circle. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Step three: move a kaleidoscope off orange coral onto trio stones as the optimizer instructs. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Move two monocles from useless anchor onto stalactite as instructed. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Log back in at the stated time and move a kaleidoscope from Bronco Brothers onto Tetrion Stones; this gets nitpicky. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Later step: in 12 hours remove a mag from Oasis Erosion and coral trio onto stalactite then move two monocles to ominous signage. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Insights ROI computes observations to show best value: break even point when you recoup and added efficiencies. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Research is a very slow process and the research optimizer site is meant to speed up research gains. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Minehead tab gives a full minehead breakdown; to be covered in a Sushi Station video. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Optimizer dashboard shows current research state: leveled shapes and positions plus observation levels. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- In 2.8 hours his stalactite reaches insight level one. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Shape optimization is compacted into the optimizer; there is also a decision tree that sets up a path to work on. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- The sushi strategy requires research level 52 for Heat of the East Wind. (Griffy 2026-04-01, [wxcTXTKzUB8 00:01:41](https://youtu.be/wxcTXTKzUB8?t=101))
- Griffy says research 52 is required but believes mobile displays a higher requirement that may change. (Griffy 2026-04-01, [wxcTXTKzUB8 00:09:19](https://youtu.be/wxcTXTKzUB8?t=559))
- Sushi station update adds sushi station mechanic to World 7, new super bits, and a new sailing island. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- New super bit Small Gratuity makes sushi generate 100% more bucks. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Tier 1 sushi bonus gives a multiplier to research XP. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Further tier bonuses give additional rolls on observations, research points, and AFK gain. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Sushi bonuses include cheaper Spelunk shop upgrades, artifact find chance, new magnifier, and cheaper onigiri upgrades. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Later bonuses: Torii onigiri offering stem region multi, 1.5x minehead currency, another research point, 25% chance for ribbons to get T1 higher. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- New super bit Less Charge puts one less mine in the minehead mini game. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Question marks on the clipboard provide hints to observation locations across the game. (Griffy 2026-02-21, [jvcxwsBebQI 00:01:00](https://youtu.be/jvcxwsBebQI?t=60))
- Progress Minehead until unlocking another magnifying glass for simultaneous observation research. (Griffy 2026-02-21, [jvcxwsBebQI 00:05:36](https://youtu.be/jvcxwsBebQI?t=336))
- Prioritize research experience including All Night Studying before rushing external bonuses. (Griffy 2026-02-21, [jvcxwsBebQI 00:06:06](https://youtu.be/jvcxwsBebQI?t=366))
- Buy the daily observation-roll upgrades which also grant extra rolls immediately and some research experience. (Griffy 2026-02-21, [jvcxwsBebQI 00:06:37](https://youtu.be/jvcxwsBebQI?t=397))
- Unlock Tiny Cogs before daily reset because acquisition is limited to one per day initially. (Griffy 2026-02-21, [jvcxwsBebQI 00:08:10](https://youtu.be/jvcxwsBebQI?t=490))
- Level ten unlocks Post-it Notes and another magnifying glass for three simultaneous observations. (Griffy 2026-02-21, [jvcxwsBebQI 00:06:06](https://youtu.be/jvcxwsBebQI?t=366))
- Rushing every external bonus before experience upgrades risks slower long-term progression. (Griffy 2026-02-21, [jvcxwsBebQI 00:07:09](https://youtu.be/jvcxwsBebQI?t=429))
- The creator is uncertain about Insight's early value and tentatively recommends waiting until stronger. (Griffy 2026-02-21, [jvcxwsBebQI 00:07:40](https://youtu.be/jvcxwsBebQI?t=460))
- Research unlocks the difficult Transcendent artifact tier. (Griffy 2026-02-21, [jvcxwsBebQI 00:01:31](https://youtu.be/jvcxwsBebQI?t=91))
- Research unlocks Zuper Bits and a new higher bit type. (Griffy 2026-02-21, [jvcxwsBebQI 00:02:34](https://youtu.be/jvcxwsBebQI?t=154))
- Research introduces Polymer Salts and a third refinery tier. (Griffy 2026-02-21, [jvcxwsBebQI 00:05:05](https://youtu.be/jvcxwsBebQI?t=305))
- Research unlocks a new higher sigil tier. (Griffy 2026-02-21, [jvcxwsBebQI 00:01:31](https://youtu.be/jvcxwsBebQI?t=91))
- Keep at least one character active for full research experience; fully offline gains depend on the AFK percentage. (Griffy 2026-02-21, [jvcxwsBebQI 00:01:00](https://youtu.be/jvcxwsBebQI?t=60))
- Roll high enough at an observation to unlock it then drag a magnifying glass onto it for experience. (Griffy 2026-02-21, [jvcxwsBebQI 00:01:31](https://youtu.be/jvcxwsBebQI?t=91))
- Research experience grants levels and points that purchase grid upgrades. (Griffy 2026-02-21, [jvcxwsBebQI 00:01:31](https://youtu.be/jvcxwsBebQI?t=91))
- Tiny Cogs provide substantial build rate. (Griffy 2026-02-21, [jvcxwsBebQI 00:02:02](https://youtu.be/jvcxwsBebQI?t=122))
- Plants can overgrow into Mega Crops that award Sticker Depot bonuses. (Griffy 2026-02-21, [jvcxwsBebQI 00:02:02](https://youtu.be/jvcxwsBebQI?t=122))
- Taking Notes supplies a substantial true research-experience multiplier. (Griffy 2026-02-21, [jvcxwsBebQI 00:07:09](https://youtu.be/jvcxwsBebQI?t=429))
- Points Every Ten adds a research point per ten research levels. (Griffy 2026-02-21, [jvcxwsBebQI 00:07:09](https://youtu.be/jvcxwsBebQI?t=429))
- Optical Monocle unlocks Insight which levels observations for more research experience. (Griffy 2026-02-21, [jvcxwsBebQI 00:07:40](https://youtu.be/jvcxwsBebQI?t=460))
- The second-to-last tunnel unlocks new research shapes whose function is not yet understood in this recap. (Griffy 2026-02-21, [jvcxwsBebQI 00:09:13](https://youtu.be/jvcxwsBebQI?t=553))
### 2023
- On family tab he keeps regular circle ovals due to space (Nocturne 2023-08-12, [xbgzLX2lQWU 00:27:06](https://youtu.be/xbgzLX2lQWU?t=1626))
- Dilapidated slush ovals give 4 percent all skill efficiency instead of 2 and are more effective; he lacks enough. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:26:05](https://youtu.be/xbgzLX2lQWU?t=1565))
- Sparkle opal gives 5 percent base all AFK gain; he finds it more effective than the 8 percent chopping efficiency sparkle oval. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:26:36](https://youtu.be/xbgzLX2lQWU?t=1596))
- He uses chopping ovals on circles (Nocturne 2023-08-12, [xbgzLX2lQWU 00:26:05](https://youtu.be/xbgzLX2lQWU?t=1565))
<!-- CLAIMS:END -->
