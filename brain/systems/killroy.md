---
name: killroy
guide_written: 2026-12-22
description: Killroy: state, how it works, links, plan, today
---
# Killroy

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistacular, Autistastic, Autistocat
- Toolbox: world-2/killroy (guide L84)
- AutoReview: Killroy
- Planner: model/killroy.py
- Creator rows: 167
- Findings: none
- Checklist: [[killroy]]: most effective point spend (Griffy/Pulse), skulls vs time, which class/character pushes rounds best (AC clouds?), how to get more rounds. He enjoys dice; show the real trade-off
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Killroy skull ratio 21.7% -> 66.7% and permanent upgrades bought in the sourced order"
coverage: partial   # audit 2026-11-28: r1 Griffy warrior-first run, r3 Griffy masterclass drops; r2 my_read
ladder:
  - {tier: 1, target: "Skulls upgrade 5 -> 16 (AutoReview target ratio)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Dungeon Credits and Pearls: exactly 1 level each once available", source: "AutoReview", date: "2026-11-28"}
  - {tier: 3, target: "Permanent: Artifact Find 5 -> more (sailing), Masterclass Drops 10 -> more, then Jade/W7 EXP/Crop Evo", source: "AutoReview", date: "2026-11-28"}
objective: {rung: 1, now: 5, target: 16, eta_days: null}
check: {cadence: weekly, who: "class of the week: Autistastic (warrior), Autistacular (archer), Autistocat (mage)", split: "class of the week, locked by Zack 2026-11-28", look_at: "skulls balance, permanent upgrade next costs"}
buffs:
  - {source: "Arcane Cultist best for Killroy: poisons + ghosts + screen coverage (Griffy 2026-08-03)", world: 2, owned: true, now: null, next: null, owner: "Autistocat"}
triggers:
  - {when: "3rd weekly fight unlocked (1%/lvl perm)", then: "add a 3rd fight to the weekly"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Weekly Killroy fights on Cat first; spend skulls on Skulls upgrade toward 16", stat: "skull ratio", gain_pct: null, unblocks: ["sailing"], source: "AutoReview + Griffy", active_min: 5, wait_hr: null, cost: null, urgent: false}
# GAP: no creator spend order for the permanent upgrades (AutoReview "Respawn: idk exacts yet"); weekly class rotates mage/warrior/archer: strongest fighter of that class gets the weekly check; AC is the mage (Zack 2026-11-27)
# audit 2026-11-28: r1 Skulls upgrade: Griffy 2025-11-02 Sn28VbELcLw 00:13:15 (first runs on the warrior for the upgrade). Target 16 = AutoReview ratio.
# audit 2026-11-28: r2 Dungeon Credits + Pearls 1 level each: no creator claim on those two; older Griffy (2022-09-17 iSC9tnCfe5g 00:04:35) pearls note is the W2 skull shop, not this. My read.
# audit 2026-11-28: r3 Masterclass Drops over more candy: Griffy 2026-07-29 _maMoJLg6YE 01:50:18; bonuses list Griffy 2026-04-23 kD7KZ5zX6Ss 00:16:17 (crop evo, artifact chance, masterclass).
# GAP: no creator claim on Killroy Dungeon Credits / Pearls upgrade
```
<!-- GOAL:END -->

## How it works
- Skulls are lost at the weekly reset (Will309 nYM6fZECXTs).

## What matters at each stage
- Zack's plan (T186): Skulls to 18, then the rest. Open question: Will309 (Dec 10, 16, 18) says Respawn to 40 first, then Time to 100.
- Silver stopwatches and gems for double or triple dips only in a Killroy merit week (Pulse sVgWWP15yak 00:01:33).

## What to skip
- Skulls on crystal mobs for the Crystalline stamp (Griffy, undated).

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Plan
- Live decision: `brain/review.yaml`.
## Today (written by the decision layer each pull)

## History and lessons (moved from Project memory 2026-11-21; dated state is history, live data wins)
- 11-16: strongest fighter of each of the 3 class lines; schedule from Toolbox, show from weekly reset until confirmed. 11-21: wants the sourced best point spend; enjoys dice for the instant gain.

<!-- STAGES:START -->
```yaml
# T262 queue 96 stages block. Stage tag per row = my read (no creator names Killroy stages); rows from the approved GOAL ladder above
# Save 20261220T2226: +1% Bonus Skulls 7, Dungeon Drops 0, Pearl Drops 0, perm Artifact Find 5, perm Masterclass Drops 10, skulls 0, damage multi 1.52
# FLAGS for spec review (ladder not changed): objective stale (5, now 7); "Skulls upgrade" mapped to the "+1% Bonus Skulls" upgrade (my read); upgrades list has an unnamed 4th entry at 0
stages:
  - {stage: "Late W6", label: "Skulls upgrade to 16", note: "Ladder r1: AutoReview target ratio", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Bonus Skulls level", data: "account.killroy.upgrades[upgrade=+1% Bonus Skulls].level", target: 16}, {name: "Skulls", data: "account.killroy.skulls"}]}
  - {stage: "Early W7", label: "Dungeon Credits + Pearls 1 level each", note: "Ladder r2", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Dungeon Drops level", data: "account.killroy.upgrades[upgrade=Dungeon Drops].level", target: 1}, {name: "Pearl Drops level", data: "account.killroy.upgrades[upgrade=Pearl Drops].level", target: 1}]}
  - {stage: "Mid W7", label: "Permanent: Artifact Find, Masterclass Drops, then Jade/W7 EXP/Crop Evo", note: "Ladder r3", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Perm Artifact Find", data: "account.killroy.permanentUpgrades.1.level"}, {name: "Perm Masterclass Drops", data: "account.killroy.permanentUpgrades.6.level"}, {name: "Perm W7 EXP", data: "account.killroy.permanentUpgrades.7.level"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (141, newest first)
**52 claims are newer than the guide above: recheck it.**
### No date (never beats a dated claim)
- A beginner character can do the kill-enemy-on-all-11-characters Killroy task with no class requirement. (Griffy, [UkL4p2ocjuU 00:34:57](https://youtu.be/UkL4p2ocjuU?t=2097))
- Don't waste weekly Killroy skulls on crystal mobs for a chance at the crystalline stamp. (Griffy, [iMPdXEXMj7g 01:42:03](https://youtu.be/iMPdXEXMj7g?t=6123))
- Spending skull shop points on crystal mobs for the crystalline stamp is a waste. (Griffy, [iMPdXEXMj7g 01:40:00](https://youtu.be/iMPdXEXMj7g?t=6000))
- Wait as long as possible to do Killroy so damage and defense can build up first. (Griffy, [Lt1hV8p84Oc 07:06:28](https://youtu.be/Lt1hV8p84Oc?t=25588))
- Only time he actually runs this talent is for Killroy; that is the only time it is worth it. (Griffy, [Lt1hV8p84Oc 08:19:31](https://youtu.be/Lt1hV8p84Oc?t=29971))
- Will do Killroy tonight with Warrior giving a full Amarok; whatever progress at tonight. (Griffy, [_nfvmtYPP8o 02:26:32](https://youtu.be/_nfvmtYPP8o?t=8792))
- Portal gives about 60k kills per hour with killer Brightside lab note and five-star cards; another player gets 11k. (Griffy, [gCL9dimuHPs 08:14:33](https://youtu.be/gCL9dimuHPs?t=29673))
- About 20 hours left to do Killroy with the Warrior who is at rats. (Griffy, [_nfvmtYPP8o 02:25:59](https://youtu.be/_nfvmtYPP8o?t=8759))
- Will run FMJ bullet and maybe double bullet when fighting Chizoar. (Griffy, [_nfvmtYPP8o 02:31:03](https://youtu.be/_nfvmtYPP8o?t=9063))
- Got 93 rocks and reminds himself to loot the Scouting Report. (Griffy, [Lt1hV8p84Oc 07:08:30](https://youtu.be/Lt1hV8p84Oc?t=25710))
- For Killroy Royal Guardian is better than Death Bringer. (Griffy, [UkL4p2ocjuU 00:51:33](https://youtu.be/UkL4p2ocjuU?t=3093))
- Still has to do Killroy. (Griffy, [_nfvmtYPP8o 08:45:24](https://youtu.be/_nfvmtYPP8o?t=31524))
- Needs 8K snakes to move up to the next map; has killed about 20000 and no longer needs spike. (Griffy, [FJTbm4zc3e0 05:53:37](https://youtu.be/FJTbm4zc3e0?t=21217))
- Plans to try Killroy at end of week for skulls to do refinery and push red salts. (Griffy, [MTn3MS1e1PU 10:51:31](https://youtu.be/MTn3MS1e1PU?t=39091))
- Building up more damage and defense first means more skulls and more bang for the buck at Killroy. (Griffy, [Lt1hV8p84Oc 07:07:28](https://youtu.be/Lt1hV8p84Oc?t=25648))
- Farm Baba Yaga every 45 minutes until the recipe drops. (Griffy, [RGUWbDv4woI 10:13:35](https://youtu.be/RGUWbDv4woI?t=36815))
- After world three roll Kilroy for refinery cycles (Griffy, [iMPdXEXMj7g 04:50:33](https://youtu.be/iMPdXEXMj7g?t=17433))
- After multi-kill plans to farm Dr Death for the damage percent card. (Griffy, [iMPdXEXMj7g 12:34:19](https://youtu.be/iMPdXEXMj7g?t=45259))
- Kill the finger pistol first on Efaunt since it's the biggest problem; head pat is manageable; has one revive. (Griffy, [MTn3MS1e1PU 15:06:38](https://youtu.be/MTn3MS1e1PU?t=54398))
- Has 15 keys for seven tries at Efaunt key; if he gets key and kills Efaunt saves about 12 hours. (Griffy, [iMPdXEXMj7g 09:49:21](https://youtu.be/iMPdXEXMj7g?t=35361))
- Salts cost reduced and easier now with Killroy; used to need seven dementia pieces per void armor before nerf (Griffy, [FJTbm4zc3e0 00:49:07](https://youtu.be/FJTbm4zc3e0?t=2947))
- If no cheese or key by end of zone, he will farm Depleted Slush for an hour. (Griffy, [_nfvmtYPP8o 00:47:59](https://youtu.be/_nfvmtYPP8o?t=2879))
- Coliseum bronze chest has 1 in 25 for cheese or key, silver 1 in 10 needing 125k; farm a couple hours and stockpile food. (Griffy, [_nfvmtYPP8o 00:53:40](https://youtu.be/_nfvmtYPP8o?t=3220))
- Only needs one key to fight Chizor; Chizor is easy if you just juke. (Griffy, [_nfvmtYPP8o 00:56:17](https://youtu.be/_nfvmtYPP8o?t=3377))
- Should be able to get Killroy with some refinery (Griffy, [MTn3MS1e1PU 00:24:07](https://youtu.be/MTn3MS1e1PU?t=1447))
- Needs 600 mimic kills which he plans to wait on (Griffy, [RGUWbDv4woI 00:15:12](https://youtu.be/RGUWbDv4woI?t=912))
- Amarok gives lots of levels so farm it more (Griffy, [RGUWbDv4woI 01:39:50](https://youtu.be/RGUWbDv4woI?t=5990))
- Cannot do Killroy for skill XP because he would have to kill rats; not doing that today (Griffy, [RGUWbDv4woI 01:50:29](https://youtu.be/RGUWbDv4woI?t=6629))
- Only 25k kills until world three; has done daily tasks with 78 hours of AFK. (Griffy, [RGUWbDv4woI 06:19:20](https://youtu.be/RGUWbDv4woI?t=22760))
- Get talent reset then push DPS and kill green slimes for hours. (Griffy, [RGUWbDv4woI 08:40:45](https://youtu.be/RGUWbDv4woI?t=31245))
- Baba Yaga unlocked; kill for talent reset and alien headband (looty). (Griffy, [RGUWbDv4woI 09:35:15](https://youtu.be/RGUWbDv4woI?t=34515))
- Pendant from goblin level 10 is skipped since it's 15 wisdom. (Griffy, [iMPdXEXMj7g 12:51:36](https://youtu.be/iMPdXEXMj7g?t=46296))
- Would only kill Camrock for the achievement; prefers using keys on normal Amarok for 5% skill AFK gains. (Griffy, [iMPdXEXMj7g 12:52:12](https://youtu.be/iMPdXEXMj7g?t=46332))
- Needs 2400 kills (84 done) for the Megalodon attempt; also wants more arrows for 50 percent collection. (Griffy, [RGUWbDv4woI 05:42:44](https://youtu.be/RGUWbDv4woI?t=20564))
- Most bosses in this game will one shot him; 97 with the setup vs 86 without. (Griffy, [RGUWbDv4woI 10:59:37](https://youtu.be/RGUWbDv4woI?t=39577))
- In World 2 skull shop buy black pearls and a white pearl for looty and maybe candy; not Plinko or crystal mob spots. (Griffy, [iMPdXEXMj7g 01:42:46](https://youtu.be/iMPdXEXMj7g?t=6166))
- Getting close to 1 million green mushroom spore kills; booking will be a nightmare for both Bowmen. (Griffy, [iMPdXEXMj7g 11:42:56](https://youtu.be/iMPdXEXMj7g?t=42176))
- Plans sand giants then Saturday efaunt attempt at about 115 hours when reaching World 3. (Griffy, [iMPdXEXMj7g 12:26:41](https://youtu.be/iMPdXEXMj7g?t=44801))
- Drop and consume Amarok keys; three tries to beat Amarok (Griffy, [L8cfVHUE1qQ 04:58:39](https://youtu.be/L8cfVHUE1qQ?t=17919))
- Slush needs tab three which needs 2000 blokes; he has 97 so slush is no go and he must cheese out Kalu. (Griffy, [_nfvmtYPP8o 00:52:38](https://youtu.be/_nfvmtYPP8o?t=3158))
- Tab three is impossible time wise; must brute force through world three. (Griffy, [_nfvmtYPP8o 01:03:19](https://youtu.be/_nfvmtYPP8o?t=3799))
- Efaunt is harder than Chizor because of instakills. (Griffy, [_nfvmtYPP8o 00:56:17](https://youtu.be/_nfvmtYPP8o?t=3377))
- Only got one Amarok slab which is bad; would have to sell items and the bow (Griffy, [L8cfVHUE1qQ 08:13:36](https://youtu.be/L8cfVHUE1qQ?t=29616))
- Not strong enough to kill Baba Yaga yet (Griffy, [L8cfVHUE1qQ 08:38:25](https://youtu.be/L8cfVHUE1qQ?t=31105))
- Baba not possible at current state; accuracy is a problem (Griffy, [L8cfVHUE1qQ 08:44:55](https://youtu.be/L8cfVHUE1qQ?t=31495))
- Last character needs to reach Amarok then dog bones (Griffy, [L8cfVHUE1qQ 09:48:26](https://youtu.be/L8cfVHUE1qQ?t=35306))
- Cannot get rat tail for vial until multi-kill. (Griffy, [MTn3MS1e1PU 10:30:44](https://youtu.be/MTn3MS1e1PU?t=37844))
- Three Amarok tries today and four after the reset; fight without taking damage (Griffy, [RGUWbDv4woI 00:29:48](https://youtu.be/RGUWbDv4woI?t=1788))
- Amarok spikes pop out with a time delay after walking over them (Griffy, [RGUWbDv4woI 00:31:03](https://youtu.be/RGUWbDv4woI?t=1863))
- Chizor will take about 25 cycles and around an hour with 25 million health. (Griffy, [_nfvmtYPP8o 00:57:19](https://youtu.be/_nfvmtYPP8o?t=3439))
- Accuracy 482 enough; needs about 150 hits to kill Baba Yaga. (Griffy, [RGUWbDv4woI 09:54:08](https://youtu.be/RGUWbDv4woI?t=35648))
- Diplidated slush has about 2.5 million health which is easy. (Griffy, [MTn3MS1e1PU 13:27:59](https://youtu.be/MTn3MS1e1PU?t=48479))
### 2026
- Killroy depends on a good week with good platforms; great on feather and poppy. (Will309 2026-12-19, [L5kisKdeeIE 0:0](https://youtu.be/L5kisKdeeIE?t=0))
- Push Killroy faster respawn to 40 ASAP once unlocked then go back to investing into time. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Buy faster respawn to 40 first, then time. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- After respawn 40, buy two time per skull upgrade until time is 100, then flip. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- Timer at 30 is not great; push to about 100 using two-to-one method: two timer levels per one bonus skulls level; flip it when over 100. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- Killroy faster respawn soft caps at 40; get it first. (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- After faster respawn 40 put time into server two and put one in the skulls (garbled). (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- Save Killroy week into merit week to double dip: 6 runs with blue gems becomes 12 and 18 with silver stopwatches. (Pulse 2026-12-06, [1x8mPyvI3RA 0:0](https://youtu.be/1x8mPyvI3RA?t=0))
- Killroy ahead of master classes personally; EXP comparison unclear. (Pulse 2026-12-06, [1x8mPyvI3RA 0:0](https://youtu.be/1x8mPyvI3RA?t=0))
- Killroy is the primary way to replenish candy stores; downstream effects are candy and the gallery multi. (Pulse 2026-12-06, [1x8mPyvI3RA 0:0](https://youtu.be/1x8mPyvI3RA?t=0))
- Push Killroy faster respawn to 40 as soon as possible (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Spend skulls before reset hits or they are wasted (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Spend Killroy skulls before the weekly reset or lose them. (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Next night plans a 10000 Plunderer's mob farm at Citron's thanks to the V Man enhancement. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Besides divinity week the only ballot he really cares about is a kill week. (Pulse 2026-11-05, [zKLctkg2_VY 00:00:34](https://youtu.be/zKLctkg2_VY?t=34))
- Fixed Kilroy's master class drops bonus not giving its full bonus (Pulse 2026-11-01, [7EkdEAkWYng 00:04:06](https://youtu.be/7EkdEAkWYng?t=246))
- Kilroy research bonus was fixed; it was always a multiplier but about 10x worse than intended; name tag is also a true multiplier. (Pulse 2026-10-23, [kbgSJRuGMRE 00:13:46](https://youtu.be/kbgSJRuGMRE?t=826))
- Fixed war server XP bonus from Kilroy not giving its full effect; long-standing bug and very big (Pulse 2026-10-21, [zGmPm34UJzs 00:07:35](https://youtu.be/zGmPm34UJzs?t=455))
- Kilroy appears to be the merit next week; don't run Kilroy this week so reset lands midway through next week. (Pulse 2026-09-23, [sVgWWP15yak 00:01:02](https://youtu.be/sVgWWP15yak?t=62))
- With reset midway through next week you can double dip for up to 12 runs using gems. (Pulse 2026-09-23, [sVgWWP15yak 00:01:33](https://youtu.be/sVgWWP15yak?t=93))
- If reset is near end of week use silver stopwatches to pull third week into merit for up to 18 runs. (Pulse 2026-09-23, [sVgWWP15yak 00:01:33](https://youtu.be/sVgWWP15yak?t=93))
- Kilroy is fantastic for restoring candy stores allowing multiple tens of thousands of candies. (Pulse 2026-09-23, [sVgWWP15yak 00:01:33](https://youtu.be/sVgWWP15yak?t=93))
- Extra weekly boss damage comes from Chocky kills and construction and cooking levels. (Pulse 2026-09-09, [0XY_KZpRW6s 00:03:34](https://youtu.be/0XY_KZpRW6s?t=214))
- He is saving silver stopwatches to try for a triple dip on Killroy merit if it comes up (Pulse 2026-08-30, [Ir7ewpBGhmo 00:15:33](https://youtu.be/Ir7ewpBGhmo?t=933))
- Kilroy skulls is the option he wants most; Kilroy is now about 10x and more with plus tech and pet. (Pulse 2026-08-28, [NMXC6aFcceM 00:08:10](https://youtu.be/NMXC6aFcceM?t=490))
- With banked silver stopwatches and reset close he can pull an extra week of Kilroy runs, getting about 18 runs and 60-70k skulls. (Pulse 2026-08-28, [NMXC6aFcceM 00:09:11](https://youtu.be/NMXC6aFcceM?t=551))
- Kilroy runs can easily give tens of thousands of hours of candy, which would replenish his spent candy stores. (Pulse 2026-08-28, [NMXC6aFcceM 00:08:41](https://youtu.be/NMXC6aFcceM?t=521))
- Arcane Cultist is probably best overall for Kilroy because of poisons and ghosts plus strong screen coverage. (Griffy 2026-08-03, [ypb7kpQov30 00:04:34](https://youtu.be/ypb7kpQov30?t=274))
- Divine Knight is among the strongest warriors for Kilroy. (Griffy 2026-08-03, [ypb7kpQov30 00:10:40](https://youtu.be/ypb7kpQov30?t=640))
- Build Kilroy over time rather than buying expensive extra progress. (Griffy 2026-07-29, [_maMoJLg6YE 01:03:23](https://youtu.be/_maMoJLg6YE?t=3803))
- He realizes he should be buying masterclass drops instead of more candy because he already has abundant candy. (Griffy 2026-07-29, [_maMoJLg6YE 01:50:18](https://youtu.be/_maMoJLg6YE?t=6618))
- Free-to-play players can reach his Kilroy level if they save enough gems. (Griffy 2026-07-29, [_maMoJLg6YE 01:01:52](https://youtu.be/_maMoJLg6YE?t=3712))
- He does not recommend spending four hundred gems on Kilroy as free-to-play because other purchases matter more. (Griffy 2026-07-29, [_maMoJLg6YE 01:02:53](https://youtu.be/_maMoJLg6YE?t=3773))
- Run Killroy every week and purchase its doubling and reset options if already spending heavily. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:15:46](https://youtu.be/kD7KZ5zX6Ss?t=946))
- Build enough Killroy progression to sustain five hundred weekly Plinko balls. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:16:17](https://youtu.be/kD7KZ5zX6Ss?t=977))
- Killroy and Billy and Killwar Prime provide crop evolution and artifact chance and masterclass and gallery bonuses. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:16:17](https://youtu.be/kD7KZ5zX6Ss?t=977))
- Killroy begins weak but its heavily time-gated progression becomes highly rewarding. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:15:46](https://youtu.be/kD7KZ5zX6Ss?t=946))
- Kilroy's portal takes you through three maps ending at Omar; Omar's quests help you get started. (Will309 2026-04-09, [-xu7dqkeksQ 0:0](https://youtu.be/-xu7dqkeksQ?t=0))
- Vote for Killroy because it supplies substantial candy and arcade balls and other progression bonuses. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:08:45](https://youtu.be/Ks4F_wrmVRA?t=525))
- The Killroy option multiplies skull-drop chance. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:08:12](https://youtu.be/Ks4F_wrmVRA?t=492))
- Silver stopwatches enabled two Killroy resets during the bonus skull week. (Griffy 2026-01-29, [dliS5ZjijlA 01:03:58](https://youtu.be/dliS5ZjijlA?t=3838))
- Killroy requires both time and gem investment. (Griffy 2026-01-29, [dliS5ZjijlA 03:22:03](https://youtu.be/dliS5ZjijlA?t=12123))
- Killroy candy rewards are strong but weaker than the previously powerful arcade balls. (Griffy 2026-01-29, [dliS5ZjijlA 00:40:45](https://youtu.be/dliS5ZjijlA?t=2445))
- Silver stopwatches advance daily and weekly resets including Killroy and work during events. (Griffy 2026-01-29, [dliS5ZjijlA 01:03:58](https://youtu.be/dliS5ZjijlA?t=3838))
### 2025
- Complete Killroy when possible. (Griffy 2025-12-27, [KZH_HUZf8rc 00:12:54](https://youtu.be/KZH_HUZf8rc?t=774))
- Do Killroy and arcade. (Griffy 2025-12-15, [m2eio1vBHvE 00:08:16](https://youtu.be/m2eio1vBHvE?t=496))
- Do Killroy even when unable to finish everything. (Griffy 2025-12-08, [jLXMoJ09P30 00:50:48](https://youtu.be/jLXMoJ09P30?t=3048))
- Killroy gives refinery cycles skipping hours; time candy and arcade balls available but not suggested early. (Griffy 2025-11-24, [UeKUd2tJM2o 00:26:17](https://youtu.be/UeKUd2tJM2o?t=1577))
- Needs 5000 kills with about 1100 now and 3k accuracy which is covered. (Griffy 2025-11-24, [UeKUd2tJM2o 01:05:35](https://youtu.be/UeKUd2tJM2o?t=3935))
- Another Killroy room unlocked; believes world four is needed to unlock it. (Griffy 2025-11-24, [UeKUd2tJM2o 00:25:46](https://youtu.be/UeKUd2tJM2o?t=1546))
- Some vials need active play; skull gains come from just doing Killroy each week. (Griffy 2025-11-20, [GFmPSIRIPX4 00:30:01](https://youtu.be/GFmPSIRIPX4?t=1801))
- Top right arm and finger pistol are one-shot mechanics; each destroyed arm speeds up others; kill top right first then finger pistol. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:17:56](https://youtu.be/ws-p4VWnZBQ?t=1076))
- Cheese with barbarian axe roll or squire dagger rang since arm hitboxes do not move. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:18:28](https://youtu.be/ws-p4VWnZBQ?t=1108))
- After all hands die the head takes maximum damage and shoots O's doing about 64 damage; defeat it. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:18:58](https://youtu.be/ws-p4VWnZBQ?t=1138))
- Ephont has six arms and an immortal head with 100000 health doing 10 damage until arms are destroyed. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:17:56](https://youtu.be/ws-p4VWnZBQ?t=1076))
- Killroy balls increased from 6 to 10 but with weekly maximum (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Do Kilroy as soon as possible even with no skulls; it is on a weekly reset and the upgrades alone are worth it. (Griffy 2025-11-02, [Sn28VbELcLw 00:02:33](https://youtu.be/Sn28VbELcLw?t=153))
- Run Kilroy with the warrior only to get the upgrade; will not get far or many skulls. (Griffy 2025-11-02, [Sn28VbELcLw 00:13:15](https://youtu.be/Sn28VbELcLw?t=795))
- Not necessary but worth getting started if you plan to play long term. (Griffy 2025-11-02, [Sn28VbELcLw 00:14:49](https://youtu.be/Sn28VbELcLw?t=889))
- Later Kilroy gives about 5000 Blinco balls per weekly rotation; six runs total but only three free then 400 gems. (Griffy 2025-11-02, [Sn28VbELcLw 00:13:48](https://youtu.be/Sn28VbELcLw?t=828))
- Kilroy pays for itself and gives net gem gains of 1000 up to 4000 depending on luck; also gives candy. (Griffy 2025-11-02, [Sn28VbELcLw 00:14:19](https://youtu.be/Sn28VbELcLw?t=859))
- Complete runs to unlock upgrades; start the timer to get the ball rolling and do not touch anything else. (Griffy 2025-11-02, [Sn28VbELcLw 00:14:49](https://youtu.be/Sn28VbELcLw?t=889))
- Baba Yaga boss will mess you up; not strong enough yet so avoid (Griffy 2025-10-31, [Gkwf75q4NUk 01:03:31](https://youtu.be/Gkwf75q4NUk?t=3811))
- Two boss types: mini bosses with spawn conditions and world bosses requiring keys; Glunko appears in slime map (Griffy 2025-10-31, [Gkwf75q4NUk 00:30:41](https://youtu.be/Gkwf75q4NUk?t=1841))
- Get dice ovals with divine knight crystal farming on sandy pots or snelbies in world 2 (Nocturne 2025-04-27, [mpiBSlozwp0 00:19:00](https://youtu.be/mpiBSlozwp0?t=1140))
### 2024
- Get as many skull points as possible on multi-kill per tier in each world; farm each mob to raise multi-kill (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:24:30](https://youtu.be/H_KxJ0Mzv7w?t=1470))
### 2023
- Killroy is a must to stay on top of weekly because it smooths tedious grinds (Griffy 2023-11-20, [8mCjENh18nA 00:03:34](https://youtu.be/8mCjENh18nA?t=214))
- Start with one attempt early game; later you can do two or even four by paying gems (Griffy 2023-11-20, [8mCjENh18nA 00:03:34](https://youtu.be/8mCjENh18nA?t=214))
- Shades of Kay adds a choice to Kilroy run, upgradable up to three times. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:02](https://youtu.be/15ho7-MpZHA?t=122))
- First Shades of Kay upgrade gives faster Kilroy respawns. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:02](https://youtu.be/15ho7-MpZHA?t=122))
- Second Shades of Kay upgrade gives increased dungeon drops. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:02](https://youtu.be/15ho7-MpZHA?t=122))
- Need to farm Amarok again. (Griffy 2023-09-23, [Bf_M-_ons70 00:05:04](https://youtu.be/Bf_M-_ons70?t=304))
- Boss needs only 900 accuracy but big old moles need 54000 accuracy for 100% hit chance; can be ignored depending on damage (Nocturne 2023-07-24, [ZKQF6D5fFLE 00:03:03](https://youtu.be/ZKQF6D5fFLE?t=183))
- Boss has 1000 trillion HP and a healing mechanic; fight is a DPS race versus healing from big old moles touching it (Nocturne 2023-07-24, [ZKQF6D5fFLE 00:03:36](https://youtu.be/ZKQF6D5fFLE?t=216))
- Moles constantly spawn and heal the boss a ridiculous amount (Nocturne 2023-07-24, [ZKQF6D5fFLE 00:05:09](https://youtu.be/ZKQF6D5fFLE?t=309))
- Nightmare Kattlekruk has eight main drops plus coins and statues and extra rewards from quests and Merit shop (Nocturne 2023-07-24, [ZKQF6D5fFLE 00:08:24](https://youtu.be/ZKQF6D5fFLE?t=504))
- Nightmare boss Sacrilegious Kattlekruk is in World 5 map Miner Mole Outskirts (Nocturne 2023-07-24, [ZKQF6D5fFLE 00:00:00](https://youtu.be/ZKQF6D5fFLE?t=0))
- Farm Kattlekruk keys at Minor Moles, crawlers and Trevor worms. (Griffy 2023-07-01, [OJmDKmBTGvY 00:03:07](https://youtu.be/OJmDKmBTGvY?t=187))
- Kattlekruk entrance on Minor Mole map has Tired Bull NPC with three quests; first is kill six million minor moles. (Griffy 2023-07-01, [OJmDKmBTGvY 00:01:34](https://youtu.be/OJmDKmBTGvY?t=94))
- Killroy in World 2 has a skull purchase for crystal spots but he does not suggest spending skulls on it. (Griffy 2023-05-08, [YLtD_LcK9ZQ 00:02:31](https://youtu.be/YLtD_LcK9ZQ?t=151))
- Killroy's bone zone shop trades 8 skulls for 2 library checkouts; spend skulls there if pushing Checkout Takeout. (Griffy 2023-02-19, [Ix_O80Stxw8 00:02:34](https://youtu.be/Ix_O80Stxw8?t=154))
### 2022
- Says Killroy is not currently possible; it is rats this week; if he gets far enough he might be able to. (Griffy 2022-11-02, [26s9nh8JwHE 09:52:07](https://youtu.be/26s9nh8JwHE?t=35527))
- Killroy resets each week so you cannot stockpile skulls or purchases. (Griffy 2022-09-17, [iSC9tnCfe5g 00:05:05](https://youtu.be/iSC9tnCfe5g?t=305))
- Until World 3 spend skulls on arcade bowls time candy and dungeon dice. (Griffy 2022-09-17, [iSC9tnCfe5g 00:04:35](https://youtu.be/iSC9tnCfe5g?t=275))
- Get at least one black pearl and one white pearl for looty for Hunter's damage. (Griffy 2022-09-17, [iSC9tnCfe5g 00:04:35](https://youtu.be/iSC9tnCfe5g?t=275))
- Each week Killroy gives a challenge to kill monsters for skulls spent in his shop and it is a major boost later. (Griffy 2022-09-17, [iSC9tnCfe5g 00:04:35](https://youtu.be/iSC9tnCfe5g?t=275))
- Kilroy's speech box now closes automatically when you open other menus to avoid accidental interaction (Griffy 2022-07-05, [wBWPZfLcCfA 00:08:44](https://youtu.be/wBWPZfLcCfA?t=524))
- Do Killroy weekly. (Griffy 2022-06-09, [MF0MoLRc02U 00:05:10](https://youtu.be/MF0MoLRc02U?t=310))
- Killroy is the new 10th character added with the World 4 update. (Griffy 2022-06-09, [MF0MoLRc02U 00:01:34](https://youtu.be/MF0MoLRc02U?t=94))
<!-- CLAIMS:END -->
