---
name: royal_armory
guide_written: 2026-12-22
description: Royal Armory: state, how it works, links, plan, today
---
# Royal Armory

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: class-specific/royal-armory (guide L197)
- AutoReview: Royal Armory
- Planner: model/royal_armory.py
- Creator rows: 291
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
```yaml
status: APPROVED   # Zack 2026-11-28 (rungs re-based Phase C finish: shelf 230 was hit on save 20261128T0256)
role: feeder
goal: "Next armory shelf (260 levels), then unlock Resource Grades (270) and the next outpost (300)"
coverage: partial   # all rungs from Toolbox data; no creator buy order found
ladder:
  - {tier: 1, target: "Armory levels 230 -> 260 (next shelf)", source: "Toolbox", date: "2026-11-28"}
  - {tier: 2, target: "270 levels unlocks Resource Grades (+1 Grade per refill: +50% max resources, +25% collection), then buy it (61.8K RGres10)", source: "Toolbox", date: "2026-11-28"}
  - {tier: 3, target: "300 levels unlocks Yumyum Outpost PTS (104K RGres11)", source: "Toolbox", date: "2026-11-28"}
now_path: "royalGuardian.armory.totalLevels"
objective: {rung: 1, now: 230, target: 260, eta_days: null}
check: {cadence: daily, who: "Autistastic", helpers: ["Autistomatic"], look_at: "Royal Guardian orbs, outposts, marble, idle deployments"}   # Zack 2026-11-28: Tastic RG #1 owns, Matic RG #2 helps (jobs.yaml)
buffs:
  - {source: "Industrial Politics (outpost rate)", world: 0, owned: null, now: null, next: null, owner: "Autistastic"}
triggers:
  - {when: "Resource Grades cost covered (61.8K RGres10)", when_path: "royalGuardian.resourceStorage[10]", op: ">=", value: 61824, then: "buy Resource Grades once 270 armory levels unlock it", source: "Toolbox"}
  - {when: "marble found", then: "spend on statue unlocks (Griffy 2026-10-16)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy the affordable armory levels each day (cheapest first, card lists them live), Royal Talent Points I 66 -> 200 when covered", stat: "armory levels", gain_pct: null, unblocks: ["shelf 260"], source: "Toolbox", active_min: 2, wait_hr: null, cost: null, urgent: false}
# gap: WAITING CREATOR: no Griffy/Pulse armory buy order (web 2026-11-28: fan guides only).
```
<!-- GOAL:END -->

## How it works
- Shelves open on total levels, so any level counts. 489 now, Super Talent Unban at 520.
- Discounted buys: Daily Shopping Spree makes the first 32 masterclass buys a day 80% cheaper (32 at his talent level). One pool for armory, Grimoire, Compass and Tesseract (Toolbox getMasterclassDiscountsLeft, game option 480). While any are left the save shows the discounted price, so a walk past them must use 5x. It goes to [[royal_armory]] first.
- Armory prices only depend on the shelf slot and that upgrade's own level (Toolbox getArmoryUpgradeCost).

## What matters at each stage
- Here now: use the discounted buys every day, cheapest level of each resource first (Pulse IWFdzzn5_UY 00:09:37, 00:11:09). Royal Guardian only really moves with the discount (Pulse UrAwekQpjOE 00:14:23).
- Later: Kingdom Sovereignty 22 brings the first priest and purifying (Pulse 6GLu_6fVods, IWFdzzn5_UY 00:11:09). Pulse's exception to cheapest first is a near Kingdom Sovereignty level.

## What to skip
- Advanced Logistics (Pulse 6GLu_6fVods). Purifying past rank 1 does nothing yet (same video).

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Plan
- Live decision: `brain/review.yaml` (Royal Armory).

## Today (written by the decision layer each pull)

<!-- STAGES:START -->
```yaml
# T264 queue 96 stages block. Stage tag per row = my read (no creator names armory stages); rows from the approved GOAL ladder above (all Toolbox)
# Save 20261220T2226: armory 467 total levels, next shelf at 480, 30 slots unlocked; Resource Grades bought (1/1); Yumyum Outpost PTS 6; Royal Talent Points I 101/200, II 13/200
# FLAGS for spec review (ladder not changed): r1 (260), r2 (270 + Resource Grades) and r3 (300 + Yumyum Outpost PTS) all passed; objective stale (230 -> 260); task line "Royal Talent Points I 66 -> 200" stale (101); no rung for the 480 shelf
stages:
  - {stage: "Early W7", label: "Armory levels to the next shelf", note: "Ladder r1", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Armory total levels", data: "account.royalGuardian.armory.totalLevels", target: 260}, {name: "Next shelf at", data: "account.royalGuardian.armory.nextShelfAt"}]}
  - {stage: "Early W7", label: "Unlock and buy Resource Grades (270 levels)", note: "Ladder r2", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Resource Grades", data: "account.royalGuardian.armory.upgrades[name=Resource_Grades].level", target: 1}]}
  - {stage: "Early W7", label: "Yumyum Outpost PTS (300 levels)", note: "Ladder r3", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Yumyum Outpost PTS", data: "account.royalGuardian.armory.upgrades[name=Yumyum_Outpost_PTS].level"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (253, newest first)
### 2026
- Fixed late-game Royal Guardian upgrade statewide propaganda not giving its bonus correctly. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- Outposts on the new mining maps were fixed and reset. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- Royal armory lists new maps and kills required; put militia on those maps to unlock them. (Pulse 2026-12-17, [Y_TWIBKezKM 0:0](https://youtu.be/Y_TWIBKezKM?t=0))
- Royal Guardian outpost points cannot be refunded; do not overinvest in Expanded Barracks. (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Advanced Logistics may become needed once nodes stop clearing around E22. (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Farm the Sandy royal statue on Royal Guardian first; its drop rate is a true multi. (Pulse 2026-11-28, [MJnPHGUgues 0:0](https://youtu.be/MJnPHGUgues?t=0))
- Purify every outpost to rank one only; rank two does nothing yet. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- Purify faster with Intel, Greater Education, Glorify and the striped hard hat spelunking upgrade. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- Dragon statue rank three needs 7,500 marble, so expect a long stay at Flombeige. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- Spread units evenly over the map; one mega outpost fails once nodes scale. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- First priest comes at Kingdom Sovereignty rank 22, fed by World 2 sand nodes; clear them daily. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- Take Expanded Barracks to three or four, then put everything into Greater Education. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- In World 4, clear the first two maps and go to Demon Genie, then straight to Flombeige for marble. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- Skip Advanced Logistics; it fell off in week one. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- Purify adds respawns on Divine Intervention and multiplies map EXP with Glorify. (Pulse 2026-11-17, [6GLu_6fVods 0:0](https://youtu.be/6GLu_6fVods?t=0))
- After the first five maps, he immediately focused Flombeiges to prepare for later Marble farming. (Pulse 2026-11-15, [hSzyEAfqjMM 00:01:16](https://youtu.be/hSzyEAfqjMM?t=76))
- Preset harder resource nodes for tomorrow and manually handle easy ones after the daily reset. (Pulse 2026-11-15, [hSzyEAfqjMM 00:09:08](https://youtu.be/hSzyEAfqjMM?t=548))
- Hold unnecessary upgrade points in reserve in case the next update makes them useful. (Pulse 2026-11-15, [hSzyEAfqjMM 00:09:57](https://youtu.be/hSzyEAfqjMM?t=597))
- World 4 Marble costs rise sharply; the third flare alone costs 7,500 and another follows, requiring extended farming. (Pulse 2026-11-15, [hSzyEAfqjMM 00:03:25](https://youtu.be/hSzyEAfqjMM?t=205))
- After four successful hits reaching 4.15, he stops the current parchment push because the next gains do not feel worth farming. (Pulse 2026-11-15, [hSzyEAfqjMM 00:02:40](https://youtu.be/hSzyEAfqjMM?t=160))
- Flombeiges has dense monster spawns, making it a useful future Marble-farming map. (Pulse 2026-11-15, [hSzyEAfqjMM 00:02:11](https://youtu.be/hSzyEAfqjMM?t=131))
- He completes maps one at a time in a snaking route because assignments are easier to change. (Pulse 2026-11-15, [hSzyEAfqjMM 00:08:57](https://youtu.be/hSzyEAfqjMM?t=537))
- A single World 4 outpost clears everything in his current setup. (Pulse 2026-11-15, [hSzyEAfqjMM 00:09:22](https://youtu.be/hSzyEAfqjMM?t=562))
- World 1 needs little micromanagement because he has more outposts than resource nodes. (Pulse 2026-11-15, [hSzyEAfqjMM 00:09:30](https://youtu.be/hSzyEAfqjMM?t=570))
- He plans to farm Flombeiges for World 4 Marble once the ongoing clearing work finishes. (Pulse 2026-11-15, [hSzyEAfqjMM 00:00:36](https://youtu.be/hSzyEAfqjMM?t=36))
- He puts excess purification effort into maps he might actively farm, hoping higher purity ranks eventually become useful. (Pulse 2026-11-15, [hSzyEAfqjMM 00:08:20](https://youtu.be/hSzyEAfqjMM?t=500))
- He adds a few cheap enchant levels because they contribute to Amber Hoard, which matters for his Spelunking focus. (Pulse 2026-11-15, [hSzyEAfqjMM 00:03:11](https://youtu.be/hSzyEAfqjMM?t=191))
- He is largely ignoring shelf upgrades to invest in Militia for Rams, though uncertain it will finish before the map unlock. (Pulse 2026-11-15, [hSzyEAfqjMM 00:09:39](https://youtu.be/hSzyEAfqjMM?t=579))
- Parchment has a refund chance that reduces the effective cost of attempts. (Pulse 2026-11-15, [hSzyEAfqjMM 00:03:05](https://youtu.be/hSzyEAfqjMM?t=185))
- He believes most top-fifty players independently chose the same direct-to-Flombeiges strategy. (Pulse 2026-11-15, [hSzyEAfqjMM 00:07:35](https://youtu.be/hSzyEAfqjMM?t=455))
- Purity ranks two, three, four, and beyond currently have no effect, according to him. (Pulse 2026-11-15, [hSzyEAfqjMM 00:08:23](https://youtu.be/hSzyEAfqjMM?t=503))
- Expanded barracks upgrade in royal garden outpost now gives a new unit up to level six instead of five; bug fixed retroactively (Pulse 2026-11-01, [7EkdEAkWYng 00:03:05](https://youtu.be/7EkdEAkWYng?t=185))
- Purity is the next chase for non-iOS-bug players and Greater Education helps with it so prepare now. (Pulse 2026-10-20, [IWFdzzn5_UY 00:05:34](https://youtu.be/IWFdzzn5_UY?t=334))
- Best marble farming order is TVs then cans (soda cans) and then floms; pearlers/clammies come in between but should be skipped. (Pulse 2026-10-20, [IWFdzzn5_UY 00:02:03](https://youtu.be/IWFdzzn5_UY?t=123))
- No reason in short or medium term to go for anything besides TVs then cans then floms since all nodes are already reachable. (Pulse 2026-10-20, [IWFdzzn5_UY 00:03:03](https://youtu.be/IWFdzzn5_UY?t=183))
- Get Expanded Barracks to level 3 or 4; level 5 was overkill. (Pulse 2026-10-20, [IWFdzzn5_UY 00:05:04](https://youtu.be/IWFdzzn5_UY?t=304))
- Use surveyors and get Intel rank 15 and trading rank 15 as a baseline. (Pulse 2026-10-20, [IWFdzzn5_UY 00:06:05](https://youtu.be/IWFdzzn5_UY?t=365))
- Then push both Intel and trading to 30 plus; he keeps them around the same and prefers pushing Intel for purity. (Pulse 2026-10-20, [IWFdzzn5_UY 00:06:05](https://youtu.be/IWFdzzn5_UY?t=365))
- Focus surveyors mostly then trading when easy to get points and send those points back into Greater Education. (Pulse 2026-10-20, [IWFdzzn5_UY 00:07:05](https://youtu.be/IWFdzzn5_UY?t=425))
- Shelf prioritization: generally buy the lowest cost node among those sharing the same resource. (Pulse 2026-10-20, [IWFdzzn5_UY 00:09:37](https://youtu.be/IWFdzzn5_UY?t=577))
- In all other situations just buy the lowest cost shelf upgrade; he buys super surveys rather than saving up. (Pulse 2026-10-20, [IWFdzzn5_UY 00:11:09](https://youtu.be/IWFdzzn5_UY?t=669))
- Bargain is fantastic; put the lion's share of points there; it accelerates Royal Guardian and reduces masterclass cost on this character. (Pulse 2026-10-20, [IWFdzzn5_UY 00:14:12](https://youtu.be/IWFdzzn5_UY?t=852))
- Focus omelette shop points on Bargain then Intervene then Emulsion. (Pulse 2026-10-20, [IWFdzzn5_UY 00:14:43](https://youtu.be/IWFdzzn5_UY?t=883))
- Equinox lock in for the Farmer Joe shelf upgrade only levels when you cloud save; some say swapping characters works. (Pulse 2026-10-20, [IWFdzzn5_UY 00:11:41](https://youtu.be/IWFdzzn5_UY?t=701))
- Skip clammies (drop pearlers) because they cost 1.77 billion and the gap between pearlers and floms is much bigger than cans to clammies. (Pulse 2026-10-20, [IWFdzzn5_UY 00:02:33](https://youtu.be/IWFdzzn5_UY?t=153))
- Ignore Advanced Logistics entirely even for edge nodes; this could change if new mechanics are introduced later. (Pulse 2026-10-20, [IWFdzzn5_UY 00:05:04](https://youtu.be/IWFdzzn5_UY?t=304))
- Workers are mostly useless since collection rate is not lacking; use guards only when needed such as World 4 hard-to-reach nodes. (Pulse 2026-10-20, [IWFdzzn5_UY 00:07:05](https://youtu.be/IWFdzzn5_UY?t=425))
- Place the little movable units on the location you want to boost and feed them via one or two support camps to push that map. (Pulse 2026-10-20, [IWFdzzn5_UY 00:07:37](https://youtu.be/IWFdzzn5_UY?t=457))
- Exception: ignore the desert militia line if close to a new Kingdom Sovereignty level because it gets commanders from new worlds sooner. (Pulse 2026-10-20, [IWFdzzn5_UY 00:10:38](https://youtu.be/IWFdzzn5_UY?t=638))
- Emulsion around level 3 is within range and highly recommended giving 50% extra chance of 1 million statues worth of XP. (Pulse 2026-10-20, [IWFdzzn5_UY 00:12:41](https://youtu.be/IWFdzzn5_UY?t=761))
- Skip Hydration because resource collection is already plentiful and it is not a strong source. (Pulse 2026-10-20, [IWFdzzn5_UY 00:13:11](https://youtu.be/IWFdzzn5_UY?t=791))
- Intervene is good and he would push it further; he is deciding between it and Bargain 12. (Pulse 2026-10-20, [IWFdzzn5_UY 00:13:41](https://youtu.be/IWFdzzn5_UY?t=821))
- Long range is worthless because other mechanics give so much range. (Pulse 2026-10-20, [IWFdzzn5_UY 00:14:12](https://youtu.be/IWFdzzn5_UY?t=852))
- Command rank is what matters now because it gives extra units and gets you to priest faster; units are good when they do not cost 12 points each. (Pulse 2026-10-20, [IWFdzzn5_UY 00:15:13](https://youtu.be/IWFdzzn5_UY?t=913))
- Purifying needs level 22 on Kingdom Sovereignty; only players who benefited from the iOS bug have reached it so prioritize it. (Pulse 2026-10-20, [IWFdzzn5_UY 00:11:09](https://youtu.be/IWFdzzn5_UY?t=669))
- Advanced Logistics is useless now; his old advice to put points in edge nodes is outdated. (Pulse 2026-10-20, [IWFdzzn5_UY 00:04:03](https://youtu.be/IWFdzzn5_UY?t=243))
- You still need a little collection rate for resource grades into the quintillions but not a huge amount. (Pulse 2026-10-20, [IWFdzzn5_UY 00:08:37](https://youtu.be/IWFdzzn5_UY?t=517))
- World 4 progression route: purple mushroom then TVs then Demon Genie finishes World 4. (Pulse 2026-10-20, [IWFdzzn5_UY 00:00:00](https://youtu.be/IWFdzzn5_UY?t=0))
- You can skip straight to TVs on reaching World 4 then go to Genies because of the Kingdom Sovereignty shelf upgrade. (Pulse 2026-10-20, [IWFdzzn5_UY 00:00:31](https://youtu.be/IWFdzzn5_UY?t=31))
- Unlock the first two locations then Genie because from Genie you can reach everything else on the map with two support camps. (Pulse 2026-10-20, [IWFdzzn5_UY 00:01:32](https://youtu.be/IWFdzzn5_UY?t=92))
- You need about four guards in expanded barracks and around command rank 7 to reach everything on the map; that is the whole meta. (Pulse 2026-10-20, [IWFdzzn5_UY 00:02:03](https://youtu.be/IWFdzzn5_UY?t=123))
- Luminous Menagerie adds a new tier letting you upgrade statues past superior to a fourth tier so marble stays relevant. (Pulse 2026-10-20, [IWFdzzn5_UY 00:03:33](https://youtu.be/IWFdzzn5_UY?t=213))
- Global Decree gives collection rate per outpost level and Global Decree RG per resource grade; both scale very well so collection rate is no longer lacking. (Pulse 2026-10-20, [IWFdzzn5_UY 00:04:33](https://youtu.be/IWFdzzn5_UY?t=273))
- Barracks level 3 is the sweet spot giving 24 extra points for Greater Education which scales with decrees and increases unit EXP for command. (Pulse 2026-10-20, [IWFdzzn5_UY 00:05:34](https://youtu.be/IWFdzzn5_UY?t=334))
- Command rank gives more units and range and collection rate stay after moving units away; his units hit command rank 8 quickly. (Pulse 2026-10-20, [IWFdzzn5_UY 00:08:07](https://youtu.be/IWFdzzn5_UY?t=487))
- Cheapest upgrades get you more shelf lines and bigger break points like global decrees and royal decree sooner so collection rate matters less. (Pulse 2026-10-20, [IWFdzzn5_UY 00:10:08](https://youtu.be/IWFdzzn5_UY?t=608))
- Glorification is good with leftover points especially for World 4 edge node demon genies to double the level up rate. (Pulse 2026-10-20, [IWFdzzn5_UY 00:13:11](https://youtu.be/IWFdzzn5_UY?t=791))
- No point in Advanced Logistics in later worlds; collection rate and range are not needed; put points in Greater Education for command rank. (Pulse 2026-10-20, [IWFdzzn5_UY 00:14:43](https://youtu.be/IWFdzzn5_UY?t=883))
- He goes sequentially through each camp supporting it with research and support camps and moving all units to the next node via move units. (Pulse 2026-10-20, [IWFdzzn5_UY 00:09:07](https://youtu.be/IWFdzzn5_UY?t=547))
- Kingdom Sovereignty with a commander gives the first location of a new world free if no outpost is built there; max TVs and skip building. (Pulse 2026-10-20, [IWFdzzn5_UY 00:01:02](https://youtu.be/IWFdzzn5_UY?t=62))
- World 4 locations take a lot to grind; the first location costs about 30 million so skipping it is a big deal. (Pulse 2026-10-20, [IWFdzzn5_UY 00:01:02](https://youtu.be/IWFdzzn5_UY?t=62))
- Assign the initial ability, open Royal Armory, acquire the resource tool, collect wheat, and build an outpost on the frog map. (Griffy 2026-10-16, [yxgmoZQ59mY 00:32:35](https://youtu.be/yxgmoZQ59mY?t=1955))
- Find marble in each world with Royal Guardian and spend it attempting statue unlocks that grant account-wide bonuses. (Griffy 2026-10-16, [yxgmoZQ59mY 00:33:54](https://youtu.be/yxgmoZQ59mY?t=2034))
- Ignore the Orblet shop at this early stage because the account cannot meaningfully access it. (Griffy 2026-10-16, [yxgmoZQ59mY 00:42:14](https://youtu.be/yxgmoZQ59mY?t=2534))
- Do not expect to defeat Verminous with Royal Guardian soon; he acknowledges other methods but is not discussing them. (Griffy 2026-10-16, [yxgmoZQ59mY 00:34:28](https://youtu.be/yxgmoZQ59mY?t=2068))
- Once the required kill counter is cleared, an outpost can be built; fences indicate its presence. (Griffy 2026-10-16, [yxgmoZQ59mY 00:38:28](https://youtu.be/yxgmoZQ59mY?t=2308))
- An orblet drops every thousand orb kills, far beyond this account's current 250-score struggle. (Griffy 2026-10-16, [yxgmoZQ59mY 00:41:49](https://youtu.be/yxgmoZQ59mY?t=2509))
- Farm Bored Beans for Royal Guardian orbs. (Griffy 2026-10-16, [yxgmoZQ59mY 00:55:13](https://youtu.be/yxgmoZQ59mY?t=3313))
- Royal Guardian has separate progression like Wind Walker or Death Bringer but does not require changing form. (Griffy 2026-10-16, [yxgmoZQ59mY 00:38:55](https://youtu.be/yxgmoZQ59mY?t=2335))
- Clear monsters actively to unlock outposts; passive options arrive much later. (Griffy 2026-10-16, [yxgmoZQ59mY 00:35:24](https://youtu.be/yxgmoZQ59mY?t=2124))
- Placed royal guardians on the new tunnel to farm the new spelunking scroll (Pulse 2026-10-16, [NEQ-qRLEfC4 00:12:51](https://youtu.be/NEQ-qRLEfC4?t=771))
- Late World 3 related royal armory upgrades now cost wool instead giving more reason to collect it; neither buff nor nerf (Pulse 2026-10-16, [NEQ-qRLEfC4 00:05:39](https://youtu.be/NEQ-qRLEfC4?t=339))
- After unlocking a statue with marble, use parchment dropped by Verminous to increase its bonus. (Griffy 2026-10-16, [yxgmoZQ59mY 00:34:40](https://youtu.be/yxgmoZQ59mY?t=2080))
- Industrial Politics multiplies outpost resource collection rate. (Griffy 2026-10-16, [yxgmoZQ59mY 00:37:35](https://youtu.be/yxgmoZQ59mY?t=2255))
- Outposts collect resources hourly but can exhaust a node, creating a time gate. (Griffy 2026-10-16, [yxgmoZQ59mY 00:37:49](https://youtu.be/yxgmoZQ59mY?t=2269))
- Royal Armory contains the class upgrade tree. (Griffy 2026-10-16, [yxgmoZQ59mY 00:38:11](https://youtu.be/yxgmoZQ59mY?t=2291))
- Warbound Politics improves both militia and personal kills toward clearing outpost requirements. (Griffy 2026-10-16, [yxgmoZQ59mY 00:38:17](https://youtu.be/yxgmoZQ59mY?t=2297))
- Outpost-specific upgrades increase credited kills; ordinary multikill and kill-per-kill do not apply. (Griffy 2026-10-16, [yxgmoZQ59mY 00:38:40](https://youtu.be/yxgmoZQ59mY?t=2320))
- Unlocking another outpost permits collecting its resources. (Griffy 2026-10-16, [yxgmoZQ59mY 00:39:11](https://youtu.be/yxgmoZQ59mY?t=2351))
- Depleting a resource node upgrades its grade the next day, and Graded Rate supplies drop rate from grades. (Griffy 2026-10-16, [yxgmoZQ59mY 00:42:34](https://youtu.be/yxgmoZQ59mY?t=2554))
- He rejects pushing outposts with insufficient prerequisites and points, valuing mainly the immediate base strength and Guardian Disciple. (Griffy 2026-10-16, [yxgmoZQ59mY 00:39:19](https://youtu.be/yxgmoZQ59mY?t=2359))
- Fixed display of royal guardian tip top source upgrade; the bonus always worked but display was inaccurate (Pulse 2026-10-16, [NEQ-qRLEfC4 00:07:11](https://youtu.be/NEQ-qRLEfC4?t=431))
- The Orblet shop offers collection rate, master-class requirement reductions, and talent points. (Griffy 2026-10-16, [yxgmoZQ59mY 00:42:03](https://youtu.be/yxgmoZQ59mY?t=2523))
- Guardian Disciple is the best talent on the page; max it. (Pulse 2026-09-23, [dnZqHGimZd0 00:17:24](https://youtu.be/dnZqHGimZd0?t=1044))
- Other buffs include artifact find chance, sushi upgrades, new atom, stealth 3x, drop rate multi, cooking mastery, and plus five Royal Armory upgrades 50% cheaper (Pulse 2026-09-22, [s5M5dcdwXc4 00:02:35](https://youtu.be/s5M5dcdwXc4?t=155))
- Royal Armory 50% cheaper upgrades is permanent and speeds Royal Armory progression; kind of necessary (Pulse 2026-09-22, [s5M5dcdwXc4 00:03:05](https://youtu.be/s5M5dcdwXc4?t=185))
- Amber Horde is really strong as royal statues scale; he hasn't invested much but says keep an eye on it as it can get crazy. (Pulse 2026-09-21, [34GYiiXpjFc 00:24:35](https://youtu.be/34GYiiXpjFc?t=1475))
- Kingdom-resource bonuses apply to Royal Guard's system. (Griffy 2026-09-21, [KHuU392EW-4 00:43:31](https://youtu.be/KHuU392EW-4?t=2611))
- Another raid pet increases parchment and marble drops which matter after Royal Guard unlocks. (Griffy 2026-09-21, [KHuU392EW-4 00:53:19](https://youtu.be/KHuU392EW-4?t=3199))
- Marble farming meta is back because the nerf was reverted (apparently a mistake); he is farming world 1 again. (Pulse 2026-09-21, [34GYiiXpjFc 00:15:52](https://youtu.be/34GYiiXpjFc?t=952))
- Recent nodes cost about 100 each and the next also 100 which will be painful; then costs return to 50. (Pulse 2026-09-21, [34GYiiXpjFc 00:19:28](https://youtu.be/34GYiiXpjFc?t=1168))
- Get surveyors to about 15 for intel; takes a day or two. (Pulse 2026-09-21, [34GYiiXpjFc 00:16:55](https://youtu.be/34GYiiXpjFc?t=1015))
- After about 15 surveyors go back to traders (Robin Hood looking guys); this is the community ballpark and will be refined later. (Pulse 2026-09-21, [34GYiiXpjFc 00:17:25](https://youtu.be/34GYiiXpjFc?t=1045))
- He is saving resources for command rank over charismatic commanders because it is a big buff that doubles this value to 50. (Pulse 2026-09-21, [34GYiiXpjFc 00:18:58](https://youtu.be/34GYiiXpjFc?t=1138))
- Castle convine and Royal Armory worth a super on your second RG (Pulse 2026-09-20, [DWEVaYI4iWA 00:11:14](https://youtu.be/DWEVaYI4iWA?t=674))
- A later shelf upgrade (statue flare? after global decree near command rank) unlocks supering royal guardian talents (Pulse 2026-09-20, [DWEVaYI4iWA 00:15:19](https://youtu.be/DWEVaYI4iWA?t=919))
- Second RG uses your highest level between master classes; can buff marble chance and collection rate or clear chance (Pulse 2026-09-20, [DWEVaYI4iWA 00:11:14](https://youtu.be/DWEVaYI4iWA?t=674))
- Amber horde gets better with more royal statues; RG line is good for supers and great for skilling (Pulse 2026-09-20, [DWEVaYI4iWA 00:15:19](https://youtu.be/DWEVaYI4iWA?t=919))
- Bug fix: marble drop chance on royal guardians dropping below 100 and causing issues is fixed; check if your marble drops were affected. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Royal Guardian commander rank now gives a new unit every rank from rank one instead of from rank four (Pulse 2026-09-18, [1r5m4CvmZ-0 00:10:42](https://youtu.be/1r5m4CvmZ-0?t=642))
- Rank EXP to rank up increased slightly retroactively so higher ranks are not arbitrarily ahead (Pulse 2026-09-18, [1r5m4CvmZ-0 00:10:42](https://youtu.be/1r5m4CvmZ-0?t=642))
- Jelly bonuses include extra cooking mastery points an extra research point royal guardian bonuses and Monles extra insight (Pulse 2026-09-18, [Clh4jktUs48 00:06:06](https://youtu.be/Clh4jktUs48?t=366))
- The time traveler 4x only affects the first three original master classes not royal guardian and the pack doesn't state this. (Pulse 2026-09-16, [G3Xku_dLfII 00:03:35](https://youtu.be/G3Xku_dLfII?t=215))
- Pit of Pages the 13th Royal Guardian talent and new spelunking speed talent is bugged and only works for RG itself. (Pulse 2026-09-16, [G3Xku_dLfII 00:05:08](https://youtu.be/G3Xku_dLfII?t=308))
- Pushing into world three, hit outposts in order Sheepy, Frostflake, Mammoths, then Quenchies; after that you can hit every node once you have more units invested. (Pulse 2026-09-11, [rLwW3ZGz5bE 00:01:00](https://youtu.be/rLwW3ZGz5bE?t=60))
- He doesn't use RG pre-stack tech; guesses opening the Royal Armory/map at all tells the game you saw it and resets; just don't open it until reset. (Pulse 2026-09-11, [rLwW3ZGz5bE 00:11:07](https://youtu.be/rLwW3ZGz5bE?t=667))
- Each command rank of an outpost adds a permanent stationary unit and 25% collection rate, but he saw no extra usable units and will ask others. (Pulse 2026-09-11, [rLwW3ZGz5bE 00:16:18](https://youtu.be/rLwW3ZGz5bE?t=978))
- New RG talent Pit of Pages gives roughly 5-6x true multi to spelunking efficiency and speed (Pulse 2026-09-05, [4RlK39k2Lqw 00:13:53](https://youtu.be/4RlK39k2Lqw?t=833))
- Going through every node is tedious, and world three will add more nodes so it won't scale well (Pulse 2026-09-05, [4RlK39k2Lqw 00:03:05](https://youtu.be/4RlK39k2Lqw?t=185))
- If you don't look at the emptied map before daily reset, the node won't rank up; you have to view it empty first (Pulse 2026-09-05, [4RlK39k2Lqw 00:04:36](https://youtu.be/4RlK39k2Lqw?t=276))
- Best player's meta: max expanded barracks, then put points in greater education because of global decree (Pulse 2026-09-05, [4RlK39k2Lqw 00:10:45](https://youtu.be/4RlK39k2Lqw?t=645))
- Dreadnoughts seems better to farm; he consistently gets 5K or more there (Pulse 2026-09-05, [4RlK39k2Lqw 00:05:39](https://youtu.be/4RlK39k2Lqw?t=339))
- Beans is also good because the beans are clustered; Ace Cow and Bigems farm there while others use dreadnoughts (Pulse 2026-09-05, [4RlK39k2Lqw 00:06:11](https://youtu.be/4RlK39k2Lqw?t=371))
- Downside of world 7 farming is no marble, but marble rates exploded so it matters little (Pulse 2026-09-05, [4RlK39k2Lqw 00:06:11](https://youtu.be/4RlK39k2Lqw?t=371))
- Players report resource changes in Royal Guardian; tremendous traders upgrade now gives extra experience per trader unit. (Pulse 2026-09-05, [bZKz9GZQm9A 00:03:33](https://youtu.be/bZKz9GZQm9A?t=213))
- Trader profession unlock appears moved earlier and cheaper; each trader unit gives extra outpost trading rank experience. (Pulse 2026-09-05, [bZKz9GZQm9A 00:04:05](https://youtu.be/bZKz9GZQm9A?t=245))
- Tech: empty all nodes, close the map, don't touch the map or armory through daily reset; it then banks time while unviewed (Pulse 2026-09-05, [4RlK39k2Lqw 00:03:36](https://youtu.be/4RlK39k2Lqw?t=216))
- Example: clear nodes in 6 hours then don't look for 18 hours; reopening gives 18 hours of progress on refreshed nodes (Pulse 2026-09-05, [4RlK39k2Lqw 00:04:06](https://youtu.be/4RlK39k2Lqw?t=246))
- He is doing strength rank on the all blitz chart, having heard strength rank and a little intervene are really good (Pulse 2026-09-05, [4RlK39k2Lqw 00:10:45](https://youtu.be/4RlK39k2Lqw?t=645))
- His decree collection is 3.6 million while top player Jake is at 1 billion, showing how it scales with investment (Pulse 2026-09-05, [4RlK39k2Lqw 00:10:45](https://youtu.be/4RlK39k2Lqw?t=645))
- New Royal Guardian content gives free royal statue levels; outpost is fairly gated on worlds. (Pulse 2026-09-04, [ofuB4YV8gkM 00:29:56](https://youtu.be/ofuB4YV8gkM?t=1796))
- Regal mobs have 61% chance to give three kills for royal guardian orbs instead of two. (Pulse 2026-09-02, [oRTdKQdYJv0 00:38:45](https://youtu.be/oRTdKQdYJv0?t=2325))
- Unlock additional kingdom worlds through shelves in the upgrade tree. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:02:01](https://youtu.be/IbKDBxBJRzQ?t=121))
- Defeat enough monsters on a map to create an outpost that houses units. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:02:13](https://youtu.be/IbKDBxBJRzQ?t=133))
- Prioritize barracks capacity because more units allow greater flexibility in unit composition. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:03:12](https://youtu.be/IbKDBxBJRzQ?t=192))
- Drag a line from an outpost to a resource and collect until that resource is depleted. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:03:39](https://youtu.be/IbKDBxBJRzQ?t=219))
- Deplete resources to upgrade their ranks; switch traders to farmers when trying to finish depletion quickly. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:04:10](https://youtu.be/IbKDBxBJRzQ?t=250))
- Use militia to conquer maps without monsters, such as mines, because they cannot be captured through active kills. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:04:19](https://youtu.be/IbKDBxBJRzQ?t=259))
- Use each world's marble in the castle for chances to unlock that world's royal-statue bonuses. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:04:58](https://youtu.be/IbKDBxBJRzQ?t=298))
- Rare parchment drops from Verminous upgrade royal statues. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:05:29](https://youtu.be/IbKDBxBJRzQ?t=329))
- Finite daily resources limit upgrade purchases, making cost reductions a priority. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:06:09](https://youtu.be/IbKDBxBJRzQ?t=369))
- Prioritize Bargain, then Talented, because upgrade cost and talent points are the hardest progression resources. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:10:44](https://youtu.be/IbKDBxBJRzQ?t=644))
- Reserve outpost points for barracks, then use traders to maximize trading ranks. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:22:22](https://youtu.be/IbKDBxBJRzQ?t=1342))
- Focus Bargain for maximum discount and talent upgrades for more points. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:22:31](https://youtu.be/IbKDBxBJRzQ?t=1351))
- Continue upgrades until resource ranks unlock and change progression. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:22:37](https://youtu.be/IbKDBxBJRzQ?t=1357))
- Place militia either on the map being actively pushed or on maps without monsters. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:22:46](https://youtu.be/IbKDBxBJRzQ?t=1366))
- Empty every resource to maximize available upgrades promptly. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:23:04](https://youtu.be/IbKDBxBJRzQ?t=1384))
- Shelf 20 unlocks Greater Education, increasing experience for that outpost's bar. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:02:56](https://youtu.be/IbKDBxBJRzQ?t=176))
- Outpost talent allocations cannot currently be reset, so each choice is permanent. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:03:03](https://youtu.be/IbKDBxBJRzQ?t=183))
- Royal Guardian's system is active. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:03:39](https://youtu.be/IbKDBxBJRzQ?t=219))
- Each thousand orb kills yields an orblet, but the orb must expire before rewards are granted. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:07:44](https://youtu.be/IbKDBxBJRzQ?t=464))
- Changing maps loses accumulated orblets and resets the count even though the orb itself carries across maps. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:07:53](https://youtu.be/IbKDBxBJRzQ?t=473))
- Push with War Bound Politics during supervised daytime play so completed outposts can be built and the character moved onward. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:18:00](https://youtu.be/IbKDBxBJRzQ?t=1080))
- Militia cannot move between worlds; each world has independent militia. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:22:55](https://youtu.be/IbKDBxBJRzQ?t=1375))
- Avoid the other two outpost upgrades; he regrets even one level because later bonuses address those needs. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:23:21](https://youtu.be/IbKDBxBJRzQ?t=1401))
- Depletable resources time-gate maps, while later rank upgrades increase available quantities. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:03:59](https://youtu.be/IbKDBxBJRzQ?t=239))
- Glorifying every map is not worthwhile yet; Wood Mushrooms might justify it because its large resource needs substantial collection rate. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:09:56](https://youtu.be/IbKDBxBJRzQ?t=596))
- Item costs are the major bottleneck, so reduce master-class costs quickly, beginning with Orblet Bargain. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:14:47](https://youtu.be/IbKDBxBJRzQ?t=887))
- Do not glorify yet; he expects it to become worthwhile later but currently considers it poor-value gambling. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:23:32](https://youtu.be/IbKDBxBJRzQ?t=1412))
- Farmers provide much higher collection rate than traders. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:18:45](https://youtu.be/IbKDBxBJRzQ?t=1125))
- Overnight, farm an established outpost for marbles and orblets; he suggests Bored Beans in World 1 and Tysons? in World 2. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:18:12](https://youtu.be/IbKDBxBJRzQ?t=1092))
- Resource grades is arguably the most important Royal Armory upgrade; being hard gated from it matters, and unlocking it gives exponential progress. (Pulse 2026-08-29, [oEq-mndoO64 00:04:07](https://youtu.be/oEq-mndoO64?t=247))
- If you have silver stopwatches saved for pushing a reset, use them all right before next reset now to unlock resource grades. (Pulse 2026-08-29, [oEq-mndoO64 00:04:07](https://youtu.be/oEq-mndoO64?t=247))
- Armory upgrades progress in order; no hard rule but cheapest upgrades are good; solo militia status is fine but less valuable now (Pulse 2026-08-29, [loL-bMjqkKY 00:10:10](https://youtu.be/loL-bMjqkKY?t=610))
- Progression is very slow so meta is buying cheapest like talent points to reach shelf 23 which upgrades nodes; mostly only iOS players have it (Pulse 2026-08-29, [loL-bMjqkKY 00:10:42](https://youtu.be/loL-bMjqkKY?t=642))
- He suspects Dreadnought Captains are the ideal World 7 spot specifically for orblets. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:18:23](https://youtu.be/IbKDBxBJRzQ?t=1103))
- Farmers have high collection rates for resources distributed across the map. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:02:20](https://youtu.be/IbKDBxBJRzQ?t=140))
- Traders fill an experience bar that grants talent points independently for each outpost. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:02:28](https://youtu.be/IbKDBxBJRzQ?t=148))
- Outpost points can expand barracks to house more farmers or traders. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:02:39](https://youtu.be/IbKDBxBJRzQ?t=159))
- Advanced Logistics increases collection rate. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:02:53](https://youtu.be/IbKDBxBJRzQ?t=173))
- Militia gradually conquers uncontrolled outposts without requiring the player to actively farm there. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:03:23](https://youtu.be/IbKDBxBJRzQ?t=203))
- The World 2 royal statue supplies multiplicative drop rate. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:05:12](https://youtu.be/IbKDBxBJRzQ?t=312))
- Damage against castle miniboss Verminous is heavily reduced and improved through shelf upgrades. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:05:17](https://youtu.be/IbKDBxBJRzQ?t=317))
- Other classes cannot obtain parchment, though killing Verminous with them can supply a Slab item. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:05:43](https://youtu.be/IbKDBxBJRzQ?t=343))
- Purchase enough upgrades in Royal Armory to unlock additional shelves. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:05:49](https://youtu.be/IbKDBxBJRzQ?t=349))
- Shelves unlock resource and outpost tools, trading ranks, new units, militia movement, and additional worlds. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:06:19](https://youtu.be/IbKDBxBJRzQ?t=379))
- Emulsion gives a chance to award one million statue experience when a Zenith cluster forms. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:08:05](https://youtu.be/IbKDBxBJRzQ?t=485))
- Extra marbles can improve Statue Flares instead of unlocking giant statues, multiplying statue experience up to twenty-five times. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:08:42](https://youtu.be/IbKDBxBJRzQ?t=522))
- Each royal statue requires its respective marble for upgrades. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:09:35](https://youtu.be/IbKDBxBJRzQ?t=575))
- Orblet shop bonuses include collection, talent points, and extra clearing kills toward new outposts. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:09:40](https://youtu.be/IbKDBxBJRzQ?t=580))
- Glorification grants outpost talent points and, he believes, experience, with a ten-percent chance costing thirty-two orblets. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:09:46](https://youtu.be/IbKDBxBJRzQ?t=586))
- Glorification grants another worker whose unit type cannot be changed. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:10:18](https://youtu.be/IbKDBxBJRzQ?t=618))
- Intervene increases the trigger chance of Regal Intervention. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:10:25](https://youtu.be/IbKDBxBJRzQ?t=625))
- Strong Rank increases experience. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:10:28](https://youtu.be/IbKDBxBJRzQ?t=628))
- Bargain reduces master-class upgrade costs, reducing progression time gates. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:10:32](https://youtu.be/IbKDBxBJRzQ?t=632))
- He recommends farming both marbles and orblets at Bored Beans rather than specializing solely in orblets. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:18:30](https://youtu.be/IbKDBxBJRzQ?t=1110))
- Resource Replenish increases collection rate based on outpost count. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:18:38](https://youtu.be/IbKDBxBJRzQ?t=1118))
- Orblet Hydration improves resource collection. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:18:53](https://youtu.be/IbKDBxBJRzQ?t=1133))
- Resource grades moved from shelf 23 to shelf 22. (Pulse 2026-08-29, [oEq-mndoO64 00:03:35](https://youtu.be/oEq-mndoO64?t=215))
- Cost of all armory upgrades lowered by 10 to 30%. (Pulse 2026-08-29, [oEq-mndoO64 00:04:07](https://youtu.be/oEq-mndoO64?t=247))
- Total upgrades required to unlock shelf 20 lowered to 44. (Pulse 2026-08-29, [oEq-mndoO64 00:04:38](https://youtu.be/oEq-mndoO64?t=278))
- Bonus per upgrade of solo militia status lowered from 5 to 4%. (Pulse 2026-08-29, [oEq-mndoO64 00:05:09](https://youtu.be/oEq-mndoO64?t=309))
- Fixed bug where Royal Guardian's Regal mobs could spawn in funky places. (Pulse 2026-08-29, [oEq-mndoO64 00:06:40](https://youtu.be/oEq-mndoO64?t=400))
- Fixed resource replenish not giving its percent collection rate; display changed to 1% per level instead of 5%, but it was giving 0%. (Pulse 2026-08-29, [oEq-mndoO64 00:06:40](https://youtu.be/oEq-mndoO64?t=400))
- The cost cut is not as extreme as the IOS one, which was about 45% or more, but still massive for the progression curve. (Pulse 2026-08-29, [oEq-mndoO64 00:04:38](https://youtu.be/oEq-mndoO64?t=278))
- He would postpone parchment farming until later because it takes substantial time. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:05:38](https://youtu.be/IbKDBxBJRzQ?t=338))
- He calls Emulsion extremely powerful, citing rapid mining-statue growth from level 620 alongside high drop rate. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:09:01](https://youtu.be/IbKDBxBJRzQ?t=541))
- He advises against investing in Advanced Logistics. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:18:51](https://youtu.be/IbKDBxBJRzQ?t=1131))
- Fixed 80% MC cost reduction for first few upgrades (Wall of Mirrors legend talent) not applying for RG; max level gives about 48 reductions, probably not reachable. (Pulse 2026-08-29, [oEq-mndoO64 00:06:10](https://youtu.be/oEq-mndoO64?t=370))
- Royal Armory upgrade spends royal resources to expand kingdom; resource collection only works on character currently on (Pulse 2026-08-29, [loL-bMjqkKY 00:09:40](https://youtu.be/loL-bMjqkKY?t=580))
- Almost no master class upgrade reductions work for Royal Guardian except the 75% pay-to-win pack (not in rotation) and the W7 legend talent (Pulse 2026-08-29, [loL-bMjqkKY 00:11:44](https://youtu.be/loL-bMjqkKY?t=704))
- First 48 master class upgrades each day are 80% cheaper and this applies; possible bug makes it apply infinitely (Pulse 2026-08-29, [loL-bMjqkKY 00:12:15](https://youtu.be/loL-bMjqkKY?t=735))
- He believes priests or other later units increase connection width. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:02:47](https://youtu.be/IbKDBxBJRzQ?t=167))
- W2 sand resources for Royal Guardian had max capacity raised 2x and 5x; he thinks it was necessary. (Pulse 2026-08-29, [oEq-mndoO64 00:03:35](https://youtu.be/oEq-mndoO64?t=215))
- Mighty militia upgrades in the Royal Armory now cost W1 cloud resources instead of W2 sand resources. (Pulse 2026-08-29, [oEq-mndoO64 00:04:38](https://youtu.be/oEq-mndoO64?t=278))
- Long-term progression is to have three dudes on your outpost (Pulse 2026-08-27, [Pam3IQCeiPU 00:05:36](https://youtu.be/Pam3IQCeiPU?t=336))
- If you have access to iOS make all purchases there as it gives a massive leg up on other players (Pulse 2026-08-27, [Pam3IQCeiPU 00:02:03](https://youtu.be/Pam3IQCeiPU?t=123))
- Meta is saving points for more guys: third on pixel range giving 25 and other two on working the node or trading experience (Pulse 2026-08-27, [Pam3IQCeiPU 00:05:36](https://youtu.be/Pam3IQCeiPU?t=336))
- Dragged connection may show red as out of range but still connects so experiment with nodes that look out of range (Pulse 2026-08-27, [Pam3IQCeiPU 00:07:07](https://youtu.be/Pam3IQCeiPU?t=427))
- Prioritize the marble drop rate node for overall game progression (Pulse 2026-08-27, [Pam3IQCeiPU 00:11:14](https://youtu.be/Pam3IQCeiPU?t=674))
- With two DKs level industrial politics on second DK to apply resource collection rate to first character (Pulse 2026-08-27, [Pam3IQCeiPU 00:21:57](https://youtu.be/Pam3IQCeiPU?t=1317))
- Currently pushing maps with main DK with all points in warbound politics; really good for pushing maps (Pulse 2026-08-27, [Pam3IQCeiPU 00:03:34](https://youtu.be/Pam3IQCeiPU?t=214))
- The orblet talent is strong; if farming orblets put the majority of points into it (Pulse 2026-08-27, [Pam3IQCeiPU 00:04:04](https://youtu.be/Pam3IQCeiPU?t=244))
- Plans orblet farming next; meta is World 7 big flat map like dreadnought captain; talent drops one orblet per 1000 kills (Pulse 2026-08-27, [Pam3IQCeiPU 00:09:10](https://youtu.be/Pam3IQCeiPU?t=550))
- iOS currently has an exponential cost reduction compared to every other platform in the new mechanic; likely a bug from overflow (Pulse 2026-08-27, [Pam3IQCeiPU 00:00:30](https://youtu.be/Pam3IQCeiPU?t=30))
- Guardian disciple has 100% uptime with 208 points (Pulse 2026-08-27, [Pam3IQCeiPU 00:04:04](https://youtu.be/Pam3IQCeiPU?t=244))
- Orblet drops at end of the 1000 kills; swapping map before that gives nothing and many players didn't know (Pulse 2026-08-27, [Pam3IQCeiPU 00:09:41](https://youtu.be/Pam3IQCeiPU?t=581))
- Don't spend points on advanced logistics (pixel range) since collection rate is only okay (Pulse 2026-08-27, [Pam3IQCeiPU 00:05:36](https://youtu.be/Pam3IQCeiPU?t=336))
- Admin clarifies PC has intended rates; intentionally only buying on iOS platform is exploiting a known issue. (Pulse 2026-08-27, [SJ81rSi7UTk 00:02:31](https://youtu.be/SJ81rSi7UTk?t=151))
- Progression curve is demoralizing: next upgrade needs another 24 grades and soon about 30 more per upgrade (Pulse 2026-08-27, [Pam3IQCeiPU 00:11:44](https://youtu.be/Pam3IQCeiPU?t=704))
- About 2500 upgrades to max them will take like a year; too long for a masterclass (Pulse 2026-08-27, [Pam3IQCeiPU 00:12:45](https://youtu.be/Pam3IQCeiPU?t=765))
- Castle convene and royal armory resource collection should work but currently don't so he unlevels them and puts one point (Pulse 2026-08-27, [Pam3IQCeiPU 00:22:27](https://youtu.be/Pam3IQCeiPU?t=1347))
- Main character goes back on unlock duty; may hit all plates after for more outposts (Pulse 2026-08-27, [Pam3IQCeiPU 00:23:28](https://youtu.be/Pam3IQCeiPU?t=1408))
- Joking meta: go to a phone store and buy upgrades on iOS. (Pulse 2026-08-27, [SJ81rSi7UTk 00:01:01](https://youtu.be/SJ81rSi7UTk?t=61))
- Admin says he leaves armory open overnight instead of sneaking but will likely move his reset. (Pulse 2026-08-27, [SJ81rSi7UTk 00:01:01](https://youtu.be/SJ81rSi7UTk?t=61))
- Progression curve is very rough from end of World 1 into World 2 with single-click upgrades and not enough sand to go around (Pulse 2026-08-27, [Pam3IQCeiPU 00:03:04](https://youtu.be/Pam3IQCeiPU?t=184))
- Warbound politics and aesthetic politics were combined on release; this is now fixed (Pulse 2026-08-27, [Pam3IQCeiPU 00:22:27](https://youtu.be/Pam3IQCeiPU?t=1347))
- Royal Guardian released with many bugs. (Pulse 2026-08-27, [SJ81rSi7UTk 00:00:00](https://youtu.be/SJ81rSi7UTk?t=0))
- No communication yet on timeline for fixing the iOS bug. (Pulse 2026-08-27, [SJ81rSi7UTk 00:01:01](https://youtu.be/SJ81rSi7UTk?t=61))
- Francis expects a patch soon to adjust numbers and equalize over coming days and weeks; early update FOMO. (Pulse 2026-08-27, [SJ81rSi7UTk 00:05:05](https://youtu.be/SJ81rSi7UTk?t=305))
- Going over 208 points spawns a second guardian disciple at the same time which allows regal mobs (Pulse 2026-08-27, [Pam3IQCeiPU 00:04:04](https://youtu.be/Pam3IQCeiPU?t=244))
- A marble drop rate node is a true multiplier on drop rate and absolutely nuts; another marble node is a decent damage multiplier (Pulse 2026-08-27, [Pam3IQCeiPU 00:10:13](https://youtu.be/Pam3IQCeiPU?t=613))
- Royal Guardian content is currently capped at world four; no content for worlds five to seven (Pulse 2026-08-27, [Pam3IQCeiPU 00:11:14](https://youtu.be/Pam3IQCeiPU?t=674))
- iOS has a bug that reduces Royal Guardian cost exponentially versus other platforms; Steam frontrunners are 160 upgrades behind iOS frontrunners. (Pulse 2026-08-27, [SJ81rSi7UTk 00:00:31](https://youtu.be/SJ81rSi7UTk?t=31))
- The gap will widen as iOS players unlock powerful upgrades early like leveling up nodes once emptied. (Pulse 2026-08-27, [SJ81rSi7UTk 00:00:31](https://youtu.be/SJ81rSi7UTk?t=31))
- Emptying a node levels it up; upgrading nodes increases max capacity and something else he doesn't remember (Pulse 2026-08-27, [Pam3IQCeiPU 00:01:32](https://youtu.be/Pam3IQCeiPU?t=92))
- Nodes level up daily because you can empty them daily; can progress further with things like silver stopwatch (Pulse 2026-08-27, [Pam3IQCeiPU 00:02:03](https://youtu.be/Pam3IQCeiPU?t=123))
- A later upgrade/worker type gives 25 pixel range wherever you place one of your guys (per Jake the front runner) (Pulse 2026-08-27, [Pam3IQCeiPU 00:05:04](https://youtu.be/Pam3IQCeiPU?t=304))
- The 75% reduction pack applies to Royal Guardian as does legend talent reduction; most other cost reductions don't apply (Pulse 2026-08-27, [Pam3IQCeiPU 00:13:17](https://youtu.be/Pam3IQCeiPU?t=797))
- Extra worker upgrades not working is an intended mechanic per developer since the worker cannot be changed. (Pulse 2026-08-27, [SJ81rSi7UTk 00:02:31](https://youtu.be/SJ81rSi7UTk?t=151))
- His solo malicious status upgrade costs 45000 while the iOS equivalent was about 5 (Pulse 2026-08-27, [Pam3IQCeiPU 00:02:33](https://youtu.be/Pam3IQCeiPU?t=153))
- Prioritize tree nodes for sticks since sticks are used in many places alongside wheat (Pulse 2026-08-27, [Pam3IQCeiPU 00:06:37](https://youtu.be/Pam3IQCeiPU?t=397))
- First node unlocked with the world two militia is hard and slow so access to sand early is valuable as sand is at a premium (Pulse 2026-08-27, [Pam3IQCeiPU 00:07:37](https://youtu.be/Pam3IQCeiPU?t=457))
- Advanced logistics is worth it at jar bridge outpost; 5 points lets you reach the side node (Pulse 2026-08-27, [Pam3IQCeiPU 00:07:07](https://youtu.be/Pam3IQCeiPU?t=427))
- World 2 order: jar bridge outpost sandy parts then mimic hole then sandbox (fast) then grandioso canyon then dunes or pincher plateau (Pulse 2026-08-27, [Pam3IQCeiPU 00:08:08](https://youtu.be/Pam3IQCeiPU?t=488))
- Ring outpost then slammer bam; skipped sand giants and doing final flat map as it should be faster; total about 12 hours (Pulse 2026-08-27, [Pam3IQCeiPU 00:08:38](https://youtu.be/Pam3IQCeiPU?t=518))
- Royal Guardian has its own talent points; all-talent-level bonuses and super talent are unusable until unlocked in the lower shelves of the Royal Armory. (Pulse 2026-08-26, [COdTo4Ulrsc 00:02:01](https://youtu.be/COdTo4Ulrsc?t=121))
- 50 new Royal Guardian talents including the new Royal Armory and the little Orby shop. (Pulse 2026-08-26, [COdTo4Ulrsc 00:00:31](https://youtu.be/COdTo4Ulrsc?t=31))
- Spend kingdom resources on 70 unique Royal Armory upgrades; most boost your commander abilities but a handful affect Idleon broadly. (Pulse 2026-08-26, [COdTo4Ulrsc 00:01:31](https://youtu.be/COdTo4Ulrsc?t=91))
- Unlock and upgrade royal statues: mega versions of regular statues giving OP multiplicative bonuses to stats like EXP and drop rate. (Pulse 2026-08-26, [COdTo4Ulrsc 00:02:01](https://youtu.be/COdTo4Ulrsc?t=121))
- Little orblet shop is accessed via the same-named Royal Guardian talent; spend orblets on permanent bonuses including automating statue leveling. (Pulse 2026-08-26, [COdTo4Ulrsc 00:02:33](https://youtu.be/COdTo4Ulrsc?t=153))
- All-master-class drops bonus does not boost Royal Guardian resource collection rates nor marble parchment or little orb drops; currently nothing for RG. (Pulse 2026-08-26, [COdTo4Ulrsc 00:11:14](https://youtu.be/COdTo4Ulrsc?t=674))
- Reduced cost of all master class upgrades bonus does reduce Royal Armory upgrade costs. (Pulse 2026-08-26, [COdTo4Ulrsc 00:11:44](https://youtu.be/COdTo4Ulrsc?t=704))
<!-- CLAIMS:END -->
