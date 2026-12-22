---
name: death_note
description: "W3 Death Note: skull tiers, multikill, when to park for it, Celestial Skulls, claims"
world: W3
guide_written: 2026-12-22
---
# Death Note

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher, Autiszemo
- Toolbox: world-3/death-note (guide L97)
- AutoReview: Death Note
- Planner: model/deathnote.py
- Creator rows: 218
- Findings: death_note_two_dbs
- Open gaps: 3: Plan Topher's Super CHOW rebuild (13 now): which maps first. Settled: counts only on him, WOWs skipped (findings/death_note_two_dbs.md) | 28: Biggie Hours (babaHour) + King Doot (babaMummy): Baba Yaga line, Death Note 'Mini boss', 24h respawn (Toolbox monster data). Not on the Toolbox dashboard, no location in Toolbox wiki. Need: where/how they spawn, whether there's a reason to run them (Death Note rank, drops), then plan on Tastic. Zack: Tastic owns every world boss + Emperor; key-based bosses need tracking
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Push every mob to the next skull, closest first; kills feed damage, portals and Voidwalker"
coverage: partial   # audit 2026-11-28: r1-r3 kill targets = game data, keep-leveling Griffy; order my_read
ladder:
  - {tier: 1, target: "Gelatinous Cuboid 90% (102M left)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "Fire Spirit 83% (170M left)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Soda Can, Flying Worm, Crawler ~62% (372-384M left)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 4, target: "Eclipse skulls (1B kills, multiplicative damage)", source: "Griffy", date: "2026-10-28"}
objective: {rung: 1, now: "90%", target: "100%", eta_days: null}
check: {cadence: daily, who: "Autiszemo + Autistopher", split: "Zemo ZOWs + CHOWs W1-W6, Topher Super CHOWs + big kills", look_at: "AFK maps of multikill chars vs closest mob"}
buffs:
  - {source: "Death Note building (multikill)", world: 3, owned: true, now: null, next: null, owner: "Autistastic"}
  - {source: "Rift Joc (2x kills)", world: 4, owned: null, now: null, next: null, owner: ""}
triggers:
  - {when: "mob hits 100%", then: "move that AFK char to next closest"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Park a multikill AFK char on Gelatinous Cuboid", stat: "skull", gain_pct: null, unblocks: [], source: "my_read", active_min: 1, wait_hr: 24, cost: null, urgent: false}
# ranks W1-W7: 300/220/280/220/200/240/195, minibosses 0. Griffy: Eclipse farming slow without big multikill.
# audit 2026-11-28: r1-r3 (Cuboid, Fire Spirit, Soda/Worm/Crawler): Griffy 2026-07-26 RnnRamcdjQ0 00:17:19 keep leveling Death Note; Griffy 2025-11-14 4nwsLYYOjtI 00:28:10 multi-kill is the best mechanic; Griffy (undated) u5UdasU9IuA 11:58:49 100M = last bonus tier (10 pts), 250M cap gives nothing. Mob order by % done = my read.
# GAP: no creator mob order for Death Note
```
<!-- GOAL:END -->

<!-- STAGES:START -->
```yaml
# T248 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above + KB Ultimate Combat Ep.2
# Ladder r1-r3 (Cuboid 90%, Fire Spirit 83%, Soda/Worm/Crawler ~62%) long passed: all now 2.4B-3.9B on 20261220T1548; 92 of 104 mobs past 1B. Eclipse (r4) is the live rung
stages:
  - {stage: "Early W6", label: "Next skull, closest mob first", note: "Push every mob to its next skull tier, closest first; world ranks rise with skulls", source: "Toolbox (ladder r1-r3); Griffy keep leveling Death Note", date: "2026-11-27",
     drivers: [{name: "W1 rank", data: "account.deathNote.0.rank"}, {name: "W2 rank", data: "account.deathNote.1.rank"}, {name: "W3 rank", data: "account.deathNote.2.rank"}, {name: "W4 rank", data: "account.deathNote.3.rank"}, {name: "W5 rank", data: "account.deathNote.4.rank"}, {name: "W6 rank", data: "account.deathNote.5.rank"}, {name: "W7 rank", data: "account.deathNote.6.rank"}]}
  - {stage: "Mid W6", label: "Multikill + last bonus tier", note: "Multikill (100% accuracy, damage 2x mob HP) is the best kill mechanic; Kill per Kill doubles Death Note kills. 100M = last bonus tier, 250M cap gives nothing", source: "Griffy 2025-11-14; Griffy (undated) 100M tier; KB Ultimate Combat Ep.2 (2022)", date: "2025-11-14",
     drivers: [{name: "Boomy Mine kills (W7)", data: "account.deathNote.6.mobs.13.kills", target: 100000000}, {name: "Shellslug kills (W7)", data: "account.deathNote.6.mobs.3.kills", target: 100000000}]}
  - {stage: "Late W6", label: "Eclipse skulls", note: "1B kills per mob = Eclipse skull, multiplicative damage; slow without big multikill", source: "Griffy", date: "2026-10-28",
     drivers: [{name: "Eamsy Earl kills (W7)", data: "account.deathNote.6.mobs.2.kills", target: 1000000000}, {name: "Pirate Deckhand kills (W7)", data: "account.deathNote.6.mobs.15.kills", target: 1000000000}]}
```
<!-- STAGES:END -->

## Zack's corrections (beat creators and math)
- 2026-12-16: Global list of the 5 quickest to finish. No candy in W7.

## How it works (mechanics, multipliers, formulas; cite source)
- 1 billion kills on a mob = Eclipse skull, multiplicative damage (Griffy 2026-10-28 C2oiRVIpmq8 01:01:59).
- Kills need 100% accuracy and double the mob's HP for multikill; multikill per tier is the strong kind (Griffy 2025-11-14 4nwsLYYOjtI 00:29:12).
- After Rift 66: Celestial Skulls, one mob at a time, need kills, a Death Bringer knockout, a Wind Walker medallion, an Arcane Cultist clear and skull drops (Pulse 2026-12-13 pPqPDlPBITI).

## What matters at each stage
- Keep it going in the background, it's a long grind without big multikill (Griffy 2026-10-28 C2oiRVIpmq8 01:02:08).
- Here now: 95 of 104 are at Eclipse, W1 to W6 all done (Will309's target, ZbaPEpGKh7I). The 9 left are W7. A short claim that finishes one goes before the park, the long ones don't.
- Glunko: 90 kills on 20261222T1325. Will309 wants 100K, Pulse 1M, on a Death Bringer with Bone Joe Pickles (0NVSqow7ohc, 6sAjlzBW2sk 00:22:28). Its multikill counts everywhere (nYM6fZECXTs).

## Links
- Feeds -> [[drop_rate]]
- Fed by <- [[ore_munchers]] competes for the same AFK seats

## Plan
- Live decision: `brain/review.yaml` (Death Note).

## Today (written by the decision layer each pull)

## History and lessons (moved from Project memory 2026-11-21; dated state is history, live data wins)
- 2026-12-21: 92 of 104 mobs are at Eclipse, the rest are W7. Not worth holding 10 parks over the new mining maps (Pulse 2026-12-16 hWKYgS0ALBk). My read on the trade.
- Autiszemo AFK plan (11-14): Super CHOWs in world order; after Biggole Mole, W3 Bloodbone, then Dedotated Ram, then W4 in order. Later rule (11-16/11-20): Zemo does 1M CHOWs W1-W6; Autistopher does Super CHOWs and kill pushes.

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (210, newest first)
**40 claims are newer than the guide above: recheck it.**
### No date (never beats a dated claim)
- Two Bowmans push Death Note and are almost done world one; they then go to green spores until world five (Griffy, [MTn3MS1e1PU 11:02:31](https://youtu.be/MTn3MS1e1PU?t=39751))
- Basically booking refinery cogs collecting bubbles and doing Death Note at this point. (Griffy, [iMPdXEXMj7g 11:42:56](https://youtu.be/iMPdXEXMj7g?t=42176))
- Nearly done world one Death Note; goal one million spore kills per hour for 7 percent cash via fungi pocketeer (Griffy, [MTn3MS1e1PU 01:21:15](https://youtu.be/MTn3MS1e1PU?t=4875))
- Work on Death Note, stamps or multi-kill to improve; has a guide on multi-kill areas; opals are truest endgame. (Griffy, [gCL9dimuHPs 08:17:14](https://youtu.be/gCL9dimuHPs?t=29834))
- Pair Death Note push with card push; prepare before needed (Griffy, [MTn3MS1e1PU 01:29:07](https://youtu.be/MTn3MS1e1PU?t=5347))
- Griffy wonders about wanting more Deathbringer bones; he definitely does not want drop rate. (Griffy, [UkL4p2ocjuU 01:52:49](https://youtu.be/UkL4p2ocjuU?t=6769))
- Checking that his death note isn't capping while he plays. (Griffy, [iMPdXEXMj7g 08:38:23](https://youtu.be/iMPdXEXMj7g?t=31103))
- Needs ten for the Death Note; Refinery doing okay. (Griffy, [_nfvmtYPP8o 02:20:18](https://youtu.be/_nfvmtYPP8o?t=8418))
- Needs enough souls; hopes to have Death Note unlocked in about a day and a half. (Griffy, [Lt1hV8p84Oc 18:56:30](https://youtu.be/Lt1hV8p84Oc?t=68190))
- Unlocking death note gives multi-kill then can farm Dr Defecus (Griffy, [iMPdXEXMj7g 07:23:37](https://youtu.be/iMPdXEXMj7g?t=26617))
- Can't wait for Death Note anymore; they just have to push walking sticks whether they like it or not. (Griffy, [Lt1hV8p84Oc [11:52:06]](https://youtu.be/Lt1hV8p84Oc?t=0))
- Zow: 100K kills per mob type with Barbarian gives percent damage; Chow: 1M kills per mob gives cooking efficiency and exp; per Barb only. (Griffy, [gCL9dimuHPs 08:20:57](https://youtu.be/gCL9dimuHPs?t=30057))
- Plan to place everyone in the same map at shrines and push death note to max. (Griffy, [_nfvmtYPP8o 06:16:24](https://youtu.be/_nfvmtYPP8o?t=22584))
- Working death note on main account; finished goblins and now wood boars then giga frogs; ends at wood mushrooms; then sending both to green spores until world five. (Griffy, [_nfvmtYPP8o 06:14:51](https://youtu.be/_nfvmtYPP8o?t=22491))
- Levelling up Death Note rank gives multi-kill percent, which raises multi-kill beyond the tier base. (Griffy, [Lt1hV8p84Oc 11:02:17](https://youtu.be/Lt1hV8p84Oc?t=39737))
- Needs 200 souls to unlock multi-kill and that will take a while (Griffy, [_nfvmtYPP8o 03:44:46](https://youtu.be/_nfvmtYPP8o?t=13486))
- Current goal is getting enough souls for Death Note which needs 200 and the new wizard should get close (Griffy, [_nfvmtYPP8o 03:50:33](https://youtu.be/_nfvmtYPP8o?t=13833))
- Working toward 100 million Death Note; has over 200 billion spore kills; has not done Kilroy this week. (Griffy, [u5UdasU9IuA 11:57:47](https://youtu.be/u5UdasU9IuA?t=43067))
- Death Note only helps with multi-kill and has to be used with the right character; it is not enough alone. (Griffy, [RGUWbDv4woI 03:42:55](https://youtu.be/RGUWbDv4woI?t=13375))
- Death Note records kills across the whole account while cards are per character. (Griffy, [RGUWbDv4woI 03:43:58](https://youtu.be/RGUWbDv4woI?t=13438))
- Having 520 souls is more than enough for multi-kill for the first couple of days (Griffy, [_nfvmtYPP8o 03:53:10](https://youtu.be/_nfvmtYPP8o?t=13990))
- Close to finishing world one Death Note; will get 1 million spore kills on both Bowmans soon. (Griffy, [RGUWbDv4woI 11:39:25](https://youtu.be/RGUWbDv4woI?t=41965))
- After this he gets Death Note and can farm materials faster; damage at 25k so far (Griffy, [_nfvmtYPP8o 03:54:46](https://youtu.be/_nfvmtYPP8o?t=14086))
- Question whether to spend skulls on refinery cycles or time candy (Griffy, [_nfvmtYPP8o 03:55:49](https://youtu.be/_nfvmtYPP8o?t=14149))
- Bowman is the easiest class to scale damage on and gets some of the highest AFK kills. (Griffy, [RGUWbDv4woI 04:06:38](https://youtu.be/RGUWbDv4woI?t=14798))
- Bowmen get the most AFK kills and easy damage via speed pots; they push death note and farm green mushroom spores. (Griffy, [gCL9dimuHPs 03:22:35](https://youtu.be/gCL9dimuHPs?t=12155))
- Not pushing Dr Death until multi-kill is good; only need 160 more then back to moonmen (Griffy, [MTn3MS1e1PU 00:21:01](https://youtu.be/MTn3MS1e1PU?t=1261))
- Death Note is worth it: ~90 charge, makes getting to Dr Death much easier and more base materials. (Griffy, [_nfvmtYPP8o 01:19:11](https://youtu.be/_nfvmtYPP8o?t=4751))
- Plans to put many points into Power Siphon on Wizard to siphon souls for Death Note. (Griffy, [_nfvmtYPP8o 01:21:48](https://youtu.be/_nfvmtYPP8o?t=4908))
- Needs to farm lots of amarok for possible gmod disguises (Griffy, [iMPdXEXMj7g 00:26:07](https://youtu.be/iMPdXEXMj7g?t=1567))
- Death Note needs salt and green mushroom spores which he should farm (Griffy, [iMPdXEXMj7g 00:26:07](https://youtu.be/iMPdXEXMj7g?t=1567))
- Death Note unlock needs 10 of something; he'll need to farm gigafrog horns. (Griffy, [_nfvmtYPP8o 00:44:13](https://youtu.be/_nfvmtYPP8o?t=2653))
- Death Note build needs 200 souls and explosive salt which needs gigafrog horns. (Griffy, [_nfvmtYPP8o 01:18:41](https://youtu.be/_nfvmtYPP8o?t=4721))
- 250 million is the Death Note cap but gives no bonus; 100 million is the last bonus worth 10 points. (Griffy, [u5UdasU9IuA 11:58:49](https://youtu.be/u5UdasU9IuA?t=43129))
- After finishing the Death Note he will move on to green mushroom spore kills. (Griffy, [Lt1hV8p84Oc 18:01:51](https://youtu.be/Lt1hV8p84Oc?t=64911))
- Telekinetic talent on cooldown would also have cleared the souls on the ground; he now has 500 souls (Griffy, [_nfvmtYPP8o 03:52:07](https://youtu.be/_nfvmtYPP8o?t=13927))
- Multi-kill is only 18 and world three does not give multi-kill so farm other things faster (Griffy, [_nfvmtYPP8o 04:29:40](https://youtu.be/_nfvmtYPP8o?t=16180))
- Death Note lets another character push world two for resources; Dr Death card gives five percent damage. (Griffy, [_nfvmtYPP8o 01:20:15](https://youtu.be/_nfvmtYPP8o?t=4815))
- He is trying to max out his world 1 Death Note (Griffy, [Lt1hV8p84Oc 11:33:44](https://youtu.be/Lt1hV8p84Oc?t=41624))
- He is down to the last couple of Death Note entries and then his Death Note will be completely done. (Griffy, [Lt1hV8p84Oc 18:01:21](https://youtu.be/Lt1hV8p84Oc?t=64881))
### 2026
- Eclipse every mob in Worlds 1 to 6; each multiplies damage. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Farm Glunko to 100K with Death Bringer and Bonejoepickles. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Eclipse Skull for worlds 1 through 6; each eclipse skull is 5% multiplicative damage. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Farm Glanco kills to 100k with DB and Bonejo Pickles? for free stats. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- World 7 death note isn't complete; mini bosses fine; need to eclipse skull World 7. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- Green mushroom skull task: get one trillion green mushroom kills in Death Note. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Green mushroom skull task: get a green mushroom knockout on your Deathbringer. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Green mushroom skull task: acquire the green mushroom medallion on your Windwalker. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Green mushroom skull task: clear the green mushroom map on your Arcane Cultist. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Next skull is red mushroom and needs two more crystal skulls. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Do the tasks on all master classes then get crystal skulls from the mob then return to the rift to upgrade. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Green mushroom skull task: find one more crystal skull (one-in-one chance); he is unsure what crystal skulls are. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Celestial skulls appear in the rift after reaching rift 66 and are the new final form of Death Note kills. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Celestial skulls are obtained one at a time in Death Note. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Complete all five tasks to get the monster's celestial skull in Death Note. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- He got the green mushroom skull by punching the mushroom then claimed it in the rift. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Skills give an account-wide bonus of 1x class XP which presumably scales and also raise the max multi-kill damage tier. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Rift skull upgrades include class XP and other likely account-wide bonuses. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Farm Glunko to 100K on Death Bringer, whose respawn mechanic speeds its timer. (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- Finish death note for World Seven and eclipse skull World Seven (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Farm Glonko kills to 100k with Death Bringer because it affects his respawn mechanic (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Do the math on whether prayers perform better with or without Fibers of Absence; player is past needing death note kills (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- The mini boss multikill bonus is global, not tied to mini bosses. (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Put every character on one map each in worlds AFK for hours then swap; got from 21 to 40 in under a day (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Put each character on a different map for a few hours, lowest kills first, to fill Death Note fast. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Speed runs reset Voidwalker's kills, so do not use him for Death Note. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- World one mobs gave about 200 to 300 kills per hour so cycle characters through worlds (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- V-Man needs about 40 Death Note entries at 1 million kills; he completed all prerequisite quests (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- A million kills on a mob gives five Death Note points, each raising multikill per tier in that world. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Reaching 100000 kills gives 10 points so each increases multi-kill per tier (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Super chowder: each 100 million Blood Berserker kills gives 1.1x cooking speed on all characters but needs 100 hours per mob (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Actively farm Glunko? with Death Bringer and Bonejoepickles to reach roughly one million kills within two or three days. (Pulse 2026-11-16, [glvAam8Mol8 00:07:41](https://youtu.be/glvAam8Mol8?t=461))
- Glunko can reach about a million kills with enough damage and bone jingles in a day or two possibly three or four. (Pulse 2026-11-12, [6sAjlzBW2sk 00:22:28](https://youtu.be/6sAjlzBW2sk?t=1348))
- Death Note mini bosses: put Death Bringer on Glunko map as it forces respawn about every 15-20 minutes. (Pulse 2026-11-12, [6sAjlzBW2sk 00:21:58](https://youtu.be/6sAjlzBW2sk?t=1318))
- Death Note is a good current building upgrade because he wants additional multikill. (Griffy 2026-11-07, [__0_dvPFI_E 00:06:19](https://youtu.be/__0_dvPFI_E?t=379))
- Eclipse skulls require one billion kills and provide multiplicative damage. (Griffy 2026-10-28, [C2oiRVIpmq8 01:01:59](https://youtu.be/C2oiRVIpmq8?t=3719))
- Farming Eclipse skulls without substantial multikill is painfully slow. (Griffy 2026-10-28, [C2oiRVIpmq8 01:02:08](https://youtu.be/C2oiRVIpmq8?t=3728))
- Strength is disproportionately strong because it counts toward death ringer for extra kills good for G mush; RG now main active alongside DK (Pulse 2026-10-16, [R2Tm1pY_1Ls 00:07:08](https://youtu.be/R2Tm1pY_1Ls?t=428))
- Voidwalker requires level 150 and one million Death Note kills for every World 1, 2, and 3 mob. (Griffy 2026-09-27, [GgGwaPlW90M 00:31:37](https://youtu.be/GgGwaPlW90M?t=1897))
- Void Speedruns reset Voidwalker's own Death Note kills, so farm the unlock kills on other characters. (Griffy 2026-09-27, [GgGwaPlW90M 00:32:01](https://youtu.be/GgGwaPlW90M?t=1921))
- At only 135,000 Green Mushroom kills hourly, avoid spending huge amounts of candy rushing the World 1-3 Voidwalker requirements. (Griffy 2026-09-27, [GgGwaPlW90M 00:32:41](https://youtu.be/GgGwaPlW90M?t=1961))
- Extra kills talent is B. (Pulse 2026-09-25, [UrAwekQpjOE 00:40:10](https://youtu.be/UrAwekQpjOE?t=2410))
- Extra kills talent is solid B: useful for Death Note (eclipse skulls) but they were doing that easily without it. (Pulse 2026-09-25, [UrAwekQpjOE 00:18:29](https://youtu.be/UrAwekQpjOE?t=1109))
- Thanatos? Teaching gives 1000 extra kills for opening portals and Death Note; additive not a multiplier. (Pulse 2026-09-25, [UrAwekQpjOE 00:17:59](https://youtu.be/UrAwekQpjOE?t=1079))
- Continue building Death Note. (Griffy 2026-09-21, [KHuU392EW-4 00:39:21](https://youtu.be/KHuU392EW-4?t=2361))
- Log on Wind Walker and kill Verminous rats to farm death note; equip vendor pickles in inventory and reload map to update health (Pulse 2026-08-27, [Pam3IQCeiPU 00:13:47](https://youtu.be/Pam3IQCeiPU?t=827))
- Do Verminous death note now; quick and significant buff: 10 points is 10 extra molecular per damage tier in all worlds; may be patched (Pulse 2026-08-27, [Pam3IQCeiPU 00:15:17](https://youtu.be/Pam3IQCeiPU?t=917))
- Wind Walker mode can farm Verminous with bone jaw pickels and max out the death note in under an hour. (Pulse 2026-08-27, [SJ81rSi7UTk 00:00:00](https://youtu.be/SJ81rSi7UTk?t=0))
- Others report the Verminous candy strategy still works; try it on your client. (Pulse 2026-08-27, [SJ81rSi7UTk 00:00:00](https://youtu.be/SJ81rSi7UTk?t=0))
- Recommended to bring a fire bow when going to farm the rats at the council (rats extermination sweep). (Pulse 2026-08-27, [SJ81rSi7UTk 00:00:31](https://youtu.be/SJ81rSi7UTk?t=31))
- Wind Walker mode is the only class and mode that allows farming and stacking this death note (Pulse 2026-08-27, [Pam3IQCeiPU 00:14:47](https://youtu.be/Pam3IQCeiPU?t=887))
- On release you could candy Verminous into counter fire range to max the card for MC true multi; endgame reported around 5-6k hours of candy. (Pulse 2026-08-27, [SJ81rSi7UTk 00:00:00](https://youtu.be/SJ81rSi7UTk?t=0))
- You can view your green mushroom kill count at the Death Note. (Pulse 2026-08-02, [GLO-nvn_VcU 00:03:04](https://youtu.be/GLO-nvn_VcU?t=184))
- Continue leveling Death Note. (Griffy 2026-07-26, [RnnRamcdjQ0 00:17:19](https://youtu.be/RnnRamcdjQ0?t=1039))
- World 1 Eclipse Skulls would strongly help Blood Berserker progression. (Griffy 2026-07-19, [aUdMKlRf_v4 00:13:23](https://youtu.be/aUdMKlRf_v4?t=803))
- He approves pushing Eclipse or Blizzard skulls while getting a head start on WOWs. (Griffy 2026-07-19, [aUdMKlRf_v4 00:26:01](https://youtu.be/aUdMKlRf_v4?t=1561))
- Rift Joc doubles kills credited toward portals and Death Note. (Griffy 2026-07-19, [8C9vFwK6bUg 00:08:42](https://youtu.be/8C9vFwK6bUg?t=522))
- Squirrel multiplies portal and Death Note kill credit by 1.5. (Griffy 2026-07-19, [8C9vFwK6bUg 00:23:32](https://youtu.be/8C9vFwK6bUg?t=1412))
- Glimbo grants 1.6-times kills and doubles sailing artifact find chance. (Griffy 2026-07-19, [8C9vFwK6bUg 00:32:16](https://youtu.be/8C9vFwK6bUg?t=1936))
- Early-world Eclipse Skulls are easy; the account is already close at Green Mushrooms and could finish using some candy. (Griffy 2026-07-19, [aUdMKlRf_v4 00:13:53](https://youtu.be/aUdMKlRf_v4?t=833))
- Prefer multikill per tier over flat multikill obols. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:03:03](https://youtu.be/kD7KZ5zX6Ss?t=183))
- Noob Sect and the lab kill bonus combine for fourfold kills in the demonstrated setup. (Griffy 2026-03-10, [UGgnjvIRdms 00:24:32](https://youtu.be/UGgnjvIRdms?t=1472))
- The new monster types add six Death Note entries. (Griffy 2026-02-21, [jvcxwsBebQI 00:10:14](https://youtu.be/jvcxwsBebQI?t=614))
- Kills per kill ballot increases portal and Death Note kill progress. (Griffy 2026-01-29, [Rr5KiEflTWE 00:03:04](https://youtu.be/Rr5KiEflTWE?t=184))
- Kills per kill increases green mushroom kills. (Griffy 2026-01-29, [Rr5KiEflTWE 00:03:35](https://youtu.be/Rr5KiEflTWE?t=215))
- More damage increases multikill tiers and helps obtain eclipse skulls. (Griffy 2026-01-29, [Rr5KiEflTWE 00:20:25](https://youtu.be/Rr5KiEflTWE?t=1225))
### 2025
- Multikill increases base resource gains. (Griffy 2025-12-08, [jLXMoJ09P30 00:05:44](https://youtu.be/jLXMoJ09P30?t=344))
- Kills per kill affects portals and Death Note but does not increase materials. (Griffy 2025-12-08, [jLXMoJ09P30 00:06:15](https://youtu.be/jLXMoJ09P30?t=375))
- Existing multikill makes fresh character progression much faster. (Griffy 2025-12-08, [jLXMoJ09P30 00:32:48](https://youtu.be/jLXMoJ09P30?t=1968))
- Multi-kill is the best mechanic: takes you from ~1000 kills/hr to 6.5 million/hr; always care and prep it. (Griffy 2025-11-14, [4nwsLYYOjtI 00:28:10](https://youtu.be/4nwsLYYOjtI?t=1690))
- 100k kills on each mob gives multi-kill per damage tier for that character; applies only to that world. (Griffy 2025-11-14, [4nwsLYYOjtI 00:28:40](https://youtu.be/4nwsLYYOjtI?t=1720))
- Common mistake: thinking any multi-kill is good; base multi-kill party dungeon keychains are among the worst, multi-kill per tier is god tier. (Griffy 2025-11-14, [4nwsLYYOjtI 00:30:48](https://youtu.be/4nwsLYYOjtI?t=1848))
- Two types: baseline multi-kill and multi-kill per tier; per tier is the goat, base is weak. (Griffy 2025-11-14, [4nwsLYYOjtI 00:29:12](https://youtu.be/4nwsLYYOjtI?t=1752))
- More multi-kill gives more base mob materials (first drop) and helps 3D prints. (Griffy 2025-11-14, [4nwsLYYOjtI 00:31:52](https://youtu.be/4nwsLYYOjtI?t=1912))
- Barbarian decimator gives kill per kill that only adds kills to portals and Death Note; multi-kill also boosts base mob material drops only. (Griffy 2025-11-14, [4nwsLYYOjtI 00:32:22](https://youtu.be/4nwsLYYOjtI?t=1942))
- Maximum damage tiers is around 51 to 52 (unsure). (Griffy 2025-11-14, [4nwsLYYOjtI 00:31:18](https://youtu.be/4nwsLYYOjtI?t=1878))
- The purple bar is damage tier; 10% multi-kill per tier with 12 damage tiers gives 120%, so more tiers means more multi-kill. (Griffy 2025-11-14, [4nwsLYYOjtI 00:30:15](https://youtu.be/4nwsLYYOjtI?t=1815))
- Used the special refinery throttle talent with gigafrog horns to build the item, and Death Note. (Griffy 2025-11-14, [4nwsLYYOjtI 00:23:00](https://youtu.be/4nwsLYYOjtI?t=1380))
- Hard to prep multi-kill in the early game because the mechanic is weak at first. (Griffy 2025-11-14, [4nwsLYYOjtI 00:28:10](https://youtu.be/4nwsLYYOjtI?t=1690))
- Death Note unlocks multi-kill, which needs 100% accuracy and double damage; a 3 HP mob needs 6 damage. (Griffy 2025-11-14, [4nwsLYYOjtI 00:27:39](https://youtu.be/4nwsLYYOjtI?t=1659))
- Red 7 gives up to 400% more Death Note kills and portal activations per kill; mid because World 7 nerf is about 90% and dynamic. (Griffy 2025-11-10, [GIs09k2bhkY 00:10:20](https://youtu.be/GIs09k2bhkY?t=620))
- Quests: 1M death note kills on all world 1-3 monsters and defeat cheese on chaotic and 12M green mushroom kills on maestro (Griffy 2025-05-14, [gLMTu-KUyX8 00:04:36](https://youtu.be/gLMTu-KUyX8?t=276))
- The Death Note is the third building on the top row and unlocks multi-kill. (Griffy 2025-03-07, [LSpilc7jenU 00:02:01](https://youtu.be/LSpilc7jenU?t=121))
- As you kill enough of each monster you increase multi-kill per tier giving credit for multiple monsters per hit. (Griffy 2025-03-07, [LSpilc7jenU 00:02:32](https://youtu.be/LSpilc7jenU?t=152))
- Between multi-kill stat and damage tiers you go from killing thousands of monsters per hour to millions. (Griffy 2025-03-07, [LSpilc7jenU 00:02:32](https://youtu.be/LSpilc7jenU?t=152))
- Bug fix: tombstone sometimes not spotting for Death Bringer. (Griffy 2025-02-04, [k7JuP6nt0JA 00:02:33](https://youtu.be/k7JuP6nt0JA?t=153))
### 2024
- Bell ring and ping rate is multiplied by death note points: 10 points for 100 million kills and 20 for each eclipse skull, per world. (Nocturne 2024-11-29, [WxZMzlfPB1s 00:49:24](https://youtu.be/WxZMzlfPB1s?t=2964))
- Upgrade this measurer bonus as much as possible fairly early since it boosts bucket fill, village exp and more; he has almost 8,000% ring and ping rate. (Nocturne 2024-11-29, [WxZMzlfPB1s 00:49:56](https://youtu.be/WxZMzlfPB1s?t=2996))
- Leveling Death Note is huge; do not worry about talent library and chest space is fine (Griffy 2024-10-06, [R3YZ6D-EHHE 00:19:42](https://youtu.be/R3YZ6D-EHHE?t=1182))
- He likely will not hit multi-kill all through World 4 so the times two kill count helps (Griffy 2024-10-06, [R3YZ6D-EHHE 00:25:16](https://youtu.be/R3YZ6D-EHHE?t=1516))
- Revenge of the pickle gives more boss kills in death note by bonjo pickles in inventory but too many cause a damage penalty (Nocturne 2024-04-13, [HxHr785Sw2E 00:26:15](https://youtu.be/HxHr785Sw2E?t=1575))
### 2023
- Beast Master's job: push shiny time with breeding and farm bars via gush kills and push Death Note and run high efficiency traps and tower defense (Griffy 2023-12-19, [XZWmzWC1_W4 00:05:35](https://youtu.be/XZWmzWC1_W4?t=335))
- Blood Berserker job: farm Zow Chow and Super Chow and AFK Death Note and fishing and mining 3D prints and cooking (Griffy 2023-12-19, [XZWmzWC1_W4 00:06:35](https://youtu.be/XZWmzWC1_W4?t=395))
- Kill Per Kill gives extra kills for Death Note opening portals; does not count for multi-kill; specifically for pushing portals. (Griffy 2023-07-25, [eAKyLU94b8M 00:03:36](https://youtu.be/eAKyLU94b8M?t=216))
- Second priority is upgrading Death Note and anything giving multi-kill per tier (Nocturne 2023-06-13, [kf2UZjn-hTc 00:21:15](https://youtu.be/kf2UZjn-hTc?t=1275))
- Death Note bonuses count for multikill; level skulls to Lava Skulls or higher before speedrun and max death note bonuses (Nocturne 2023-05-23, [MwFgbP9j56U 00:13:23](https://youtu.be/MwFgbP9j56U?t=803))
- First quest requires 1 million kills on death note with every mob in worlds 1 to 3. (Griffy 2023-05-20, [D8BqkMdbfM0 00:02:04](https://youtu.be/D8BqkMdbfM0?t=124))
- First quest Species Slayer needs Death Note at 1M kills on all monsters in worlds 1-3; check progress at World 3 Death Note (Nocturne 2023-05-20, [ZrRiNMW9C1k 00:01:05](https://youtu.be/ZrRiNMW9C1k?t=65))
- After completing kills visit the Death Note at least once then return to the quest giver for the next quest (Nocturne 2023-05-20, [ZrRiNMW9C1k 00:02:11](https://youtu.be/ZrRiNMW9C1k?t=131))
- Every mob in worlds 1-3 needs at least a blue skull; purple or red skulls also count (Nocturne 2023-05-20, [ZrRiNMW9C1k 00:01:05](https://youtu.be/ZrRiNMW9C1k?t=65))
- If Death Note kills were completed before accepting the quest you may need to change map or world or restart the game for it to update (Nocturne 2023-05-20, [ZrRiNMW9C1k 00:02:11](https://youtu.be/ZrRiNMW9C1k?t=131))
- Kills on other characters do not count so ignore Death Note for this quest (Nocturne 2023-05-20, [ZrRiNMW9C1k 00:03:47](https://youtu.be/ZrRiNMW9C1k?t=227))
- Death Note kills for Species Slayer do not need to be done on the Maestroman (Nocturne 2023-05-20, [ZrRiNMW9C1k 00:01:38](https://youtu.be/ZrRiNMW9C1k?t=98))
- Divine Knight works better in low mob density maps like wood mushrooms or blood boats; good for farming death note for those creatures. (Griffy 2023-01-31, [5rbPPdbqPc8 00:04:37](https://youtu.be/5rbPPdbqPc8?t=277))
### 2022
- Death Note introduces multi-kill: need 100 percent accuracy and 1.5 times max damage of monster; upgrading increases base multi-kill (Griffy 2022-10-07, [eUKhDa1o1Ig 00:05:10](https://youtu.be/eUKhDa1o1Ig?t=310))
- He has a massive multi-kill guide (Griffy 2022-10-07, [eUKhDa1o1Ig 00:05:10](https://youtu.be/eUKhDa1o1Ig?t=310))
- Then choose between Multi-Kill for portals or Death Note increase; his priority lately is Death Note via Monster Decimator (Nocturne 2022-08-13, [ny-cHin3F04 00:05:58](https://youtu.be/ny-cHin3F04?t=358))
- Zab achievement of 125 rooms in the World 2 party dungeon gives 6% base multi-kill for all characters (Griffy 2022-08-06, [i2zULl8ujlo 00:02:32](https://youtu.be/i2zULl8ujlo?t=152))
- OZO just passing by achievement (past 30 rooms in World 2 party dungeon) gives 2% base multi-kill (Griffy 2022-08-06, [i2zULl8ujlo 00:02:32](https://youtu.be/i2zULl8ujlo?t=152))
- Two cute to live achievement gives 5% total multi-kill on all monsters, effectively base multi-kill (Griffy 2022-08-06, [i2zULl8ujlo 00:03:03](https://youtu.be/i2zULl8ujlo?t=183))
- At damage tier 3 or higher multi-kill per tier is better; at three or lower base multi-kill is better (Griffy 2022-08-06, [i2zULl8ujlo 00:02:01](https://youtu.be/i2zULl8ujlo?t=121))
- For rare drop farming use drop rate and mob respawn over multi-kill because multi-kill only boosts base materials (Griffy 2022-08-06, [i2zULl8ujlo 00:08:07](https://youtu.be/i2zULl8ujlo?t=487))
- The wiki has almost nothing on multi-kill so the explanation relied on external help and the math gets much more complicated (Griffy 2022-08-06, [i2zULl8ujlo 00:02:01](https://youtu.be/i2zULl8ujlo?t=121))
- Death Note is largest multi-kill bonus for mob drops; he gets about 85% per damage tier (Nocturne 2022-08-06, [kUWzxx2EWKQ 00:10:05](https://youtu.be/kUWzxx2EWKQ?t=605))
- Both base multi-kill and multi-kill per tier are required late game (Griffy 2022-08-06, [i2zULl8ujlo 00:02:01](https://youtu.be/i2zULl8ujlo?t=121))
- To proc multi-kill you need 100% accuracy and 2x max damage of the mob's total HP (Griffy 2022-08-06, [i2zULl8ujlo 00:00:00](https://youtu.be/i2zULl8ujlo?t=0))
- Base kill is 1 which equals 100% multi-kill; every multi-kill percent is added on top of that (Griffy 2022-08-06, [i2zULl8ujlo 00:00:30](https://youtu.be/i2zULl8ujlo?t=30))
- Multi-kill doesn't affect experience or rare drops but increases base materials received so it's very strong for 3D printing (Griffy 2022-08-06, [i2zULl8ujlo 00:00:30](https://youtu.be/i2zULl8ujlo?t=30))
- Multi-kill splits into additive base multi-kill and multiplicative multi-kill per tier (Griffy 2022-08-06, [i2zULl8ujlo 00:00:30](https://youtu.be/i2zULl8ujlo?t=30))
- Base multi-kill is a flat additive; 150% plus a 30% necklace equals 180% (Griffy 2022-08-06, [i2zULl8ujlo 00:01:00](https://youtu.be/i2zULl8ujlo?t=60))
- Per tier uses the damage tier shown at the bottom of the AFK menu; 50% per tier at x5 tier equals 250% total (Griffy 2022-08-06, [i2zULl8ujlo 00:01:00](https://youtu.be/i2zULl8ujlo?t=60))
- Death Note construction can be upgraded to level 51 for a max of 100 base multi-kill (Griffy 2022-08-06, [i2zULl8ujlo 00:03:03](https://youtu.be/i2zULl8ujlo?t=183))
- Death Note itself gives multi-kill per tier for that specific world; progress doesn't carry over between worlds' Death Notes (Griffy 2022-08-06, [i2zULl8ujlo 00:03:03](https://youtu.be/i2zULl8ujlo?t=183))
- Salt Lick has multi-kill percent bought with purple salts, on page two (Griffy 2022-08-06, [i2zULl8ujlo 00:04:36](https://youtu.be/i2zULl8ujlo?t=276))
- Mob respawn increases kills per hour by reducing the time mobs spend dead (Griffy 2022-08-06, [i2zULl8ujlo 00:06:37](https://youtu.be/i2zULl8ujlo?t=397))
- Mob respawn is loaded when entering a map so your gear from the previous map shows in the next map (Griffy 2022-08-06, [i2zULl8ujlo 00:06:37](https://youtu.be/i2zULl8ujlo?t=397))
- Mob respawn maximizes base kills for rare drops; a mix of multi-kill and mob respawn goes a long way (Griffy 2022-08-06, [i2zULl8ujlo 00:06:37](https://youtu.be/i2zULl8ujlo?t=397))
- Grim Reaper star sign gives 2% mob respawn; Grim Reaper Major gives 4% at level 60 or higher (Griffy 2022-08-06, [i2zULl8ujlo 00:07:07](https://youtu.be/i2zULl8ujlo?t=427))
- Late-game diabolical weapons give mob respawn: gauntlets 10%, flesh reaper 8%, continuity 8%, optical 8% (Griffy 2022-08-06, [i2zULl8ujlo 00:07:07](https://youtu.be/i2zULl8ujlo?t=427))
- Deathly cluster pendant gives 10% mob respawn; cheese orc blankie 3%; craftable upgradable chisor's caustic scarf 5% (Griffy 2022-08-06, [i2zULl8ujlo 00:07:37](https://youtu.be/i2zULl8ujlo?t=457))
- Damage needed for each next tier doubles; green mushrooms with 10 HP need 20 to proc then 40 for x2 and 80 for x3 (Griffy 2022-08-06, [i2zULl8ujlo 00:01:31](https://youtu.be/i2zULl8ujlo?t=91))
- Arcade Golden Ball shop (when in rotation) gives multi-kill per tier maxing at 5% at level 100, a good multiplier (Griffy 2022-08-06, [i2zULl8ujlo 00:03:03](https://youtu.be/i2zULl8ujlo?t=183))
- Slow energy drink vial from Frozen Souls gives multi-kill and scales with the number of skulls you have (Griffy 2022-08-06, [i2zULl8ujlo 00:04:05](https://youtu.be/i2zULl8ujlo?t=245))
- Utilitarian capsule gives printer sample percent, multi-kill per tier and cash percent; half decent (Griffy 2022-08-06, [i2zULl8ujlo 00:04:05](https://youtu.be/i2zULl8ujlo?t=245))
- Calingo star sign gives +15 base multi-kill but better star signs exist so not suggested (Griffy 2022-08-06, [i2zULl8ujlo 00:05:06](https://youtu.be/i2zULl8ujlo?t=306))
- Opals give base multi-kill: bronze 1%, silver 2%, gold 3% +1 weapon power, platinum 5% +1 WP, dementia 10% +2 WP (Griffy 2022-08-06, [i2zULl8ujlo 00:05:06](https://youtu.be/i2zULl8ujlo?t=306))
- Wood chip gives 15 multi-kill per tier and multiple can be equipped on one character so it stacks as high as you want (Griffy 2022-08-06, [i2zULl8ujlo 00:05:36](https://youtu.be/i2zULl8ujlo?t=336))
- Nuka cake fedora from the Nuka cake achievement gives 15 multi-kill (Griffy 2022-08-06, [i2zULl8ujlo 00:06:07](https://youtu.be/i2zULl8ujlo?t=367))
- Hollow tail pendant bought in the flurbo shop gives 30 multi-kill (Griffy 2022-08-06, [i2zULl8ujlo 00:06:07](https://youtu.be/i2zULl8ujlo?t=367))
- Keychain can roll two multi-kill stats for a max of 24 multi-kill per keychain but that roll is hard to get (Griffy 2022-08-06, [i2zULl8ujlo 00:06:07](https://youtu.be/i2zULl8ujlo?t=367))
- Tier 3 keychain gives 1 weapon power, 10 defense and up to 6% mob respawn per misc stat, max 12; hard roll (Griffy 2022-08-06, [i2zULl8ujlo 00:07:37](https://youtu.be/i2zULl8ujlo?t=457))
- Goldfish vial gives a percent chance for an extra kill, so one kill equals two (Griffy 2022-08-06, [i2zULl8ujlo 00:08:37](https://youtu.be/i2zULl8ujlo?t=517))
- Killer's brightside note gives a flat 2x monster kills, which is massive (Griffy 2022-08-06, [i2zULl8ujlo 00:09:38](https://youtu.be/i2zULl8ujlo?t=578))
- Killer's Brightside does not boost mob drop rate but levels Death Note for more multi-kill (Nocturne 2022-08-06, [kUWzxx2EWKQ 00:10:36](https://youtu.be/kUWzxx2EWKQ?t=636))
- Only one multi-kill card, Calami from World 4, gives up to 7% multi-kill per tier at four star (Griffy 2022-08-06, [i2zULl8ujlo 00:03:35](https://youtu.be/i2zULl8ujlo?t=215))
- Multi-kill is a construction unlocked as soon as you enter World 3 with the Death Note (Griffy 2022-08-06, [i2zULl8ujlo 00:00:00](https://youtu.be/i2zULl8ujlo?t=0))
- Only one stamp gives base multi-kill; the price racks up quickly; it drops from most World 3 creatures from blokes to thermasters and from chisor (Griffy 2022-08-06, [i2zULl8ujlo 00:05:06](https://youtu.be/i2zULl8ujlo?t=306))
- Death Note kill count no longer goes wrong on mobile at about 2 billion kills (Griffy 2022-07-05, [wBWPZfLcCfA 00:04:35](https://youtu.be/wBWPZfLcCfA?t=275))
- Death Note building gives +2% multi-kill to all worlds per level. (Nocturne 2022-06-05, [FSBItJJoBkE 00:01:02](https://youtu.be/FSBItJJoBkE?t=62))
- Warns his build is very late game with a full Blurble death note so time candy needs vary per person. (Griffy 2022-05-26, [CZrt21NOca4 00:01:00](https://youtu.be/CZrt21NOca4?t=60))
- Monster gives 1 point at 25000 kills and 2 points at 100000 kills and so on (Nocturne 2022-03-12, [EDD8bzILA2s 00:01:33](https://youtu.be/EDD8bzILA2s?t=93))
- Death Note can be upgraded to level 50 and each level after the first gives 2% more Multi-Kill (Nocturne 2022-03-12, [EDD8bzILA2s 00:00:00](https://youtu.be/EDD8bzILA2s?t=0))
- At level 32 (31 additional levels) he gets 62% more Multi-Kill bonus (Nocturne 2022-03-12, [EDD8bzILA2s 00:00:00](https://youtu.be/EDD8bzILA2s?t=0))
- Each Death Note upgrade level needs more Orange Salt and Forest Souls and more build time depending on total build rate (Nocturne 2022-03-12, [EDD8bzILA2s 00:00:31](https://youtu.be/EDD8bzILA2s?t=31))
- Left side shows each monster with total combined kills from all characters and your current point icon for it (Nocturne 2022-03-12, [EDD8bzILA2s 00:01:03](https://youtu.be/EDD8bzILA2s?t=63))
- Bottom of the menu adds up all monster points for the world (Nocturne 2022-03-12, [EDD8bzILA2s 00:01:03](https://youtu.be/EDD8bzILA2s?t=63))
- Each world has a different total Multi-Kill per tier (Nocturne 2022-03-12, [EDD8bzILA2s 00:01:33](https://youtu.be/EDD8bzILA2s?t=93))
- Total points equal the Multi-Kill gained per damage tier which is shown in the AFK menu (Nocturne 2022-03-12, [EDD8bzILA2s 00:01:33](https://youtu.be/EDD8bzILA2s?t=93))
- More Multi-Kill gives more XP and resources from that monster (Nocturne 2022-03-12, [EDD8bzILA2s 00:02:03](https://youtu.be/EDD8bzILA2s?t=123))
- 1318% Multi-Kill means roughly 13 times more XP per hour and drops per hour from that monster (Nocturne 2022-03-12, [EDD8bzILA2s 00:02:34](https://youtu.be/EDD8bzILA2s?t=154))
- Current damage tier is based on the maximum damage among your characters (Nocturne 2022-03-12, [EDD8bzILA2s 00:02:34](https://youtu.be/EDD8bzILA2s?t=154))
- Multi-Kill per tier times damage tier: 75% times 16 gives 1200% more Multi-Kill (Nocturne 2022-03-12, [EDD8bzILA2s 00:03:07](https://youtu.be/EDD8bzILA2s?t=187))
- Total Multi-Kill per monster comes from Death Note tiers plus Arcade and Overkill Stamp (Nocturne 2022-03-12, [EDD8bzILA2s 00:03:38](https://youtu.be/EDD8bzILA2s?t=218))
- Death Note menu shows each world and its monsters; page 2 is Yum Yum Desert and page 3 is Frostbite Tundra (Nocturne 2022-03-12, [EDD8bzILA2s 00:00:31](https://youtu.be/EDD8bzILA2s?t=31))
- Arcade shop gives additional 2.59% Multi-Kill per tier (Nocturne 2022-03-12, [EDD8bzILA2s 00:03:07](https://youtu.be/EDD8bzILA2s?t=187))
- The arcade bonus adds roughly 42% more Multi-Kill in total (Nocturne 2022-03-12, [EDD8bzILA2s 00:03:38](https://youtu.be/EDD8bzILA2s?t=218))
- Building Death Note requires Orange Salts from the Refinery and Forest Souls from Worship (Nocturne 2022-03-12, [EDD8bzILA2s 00:00:00](https://youtu.be/EDD8bzILA2s?t=0))
- He expects more Death Note pages as more worlds are added (Nocturne 2022-03-12, [EDD8bzILA2s 00:01:03](https://youtu.be/EDD8bzILA2s?t=63))
- Death Note is a World 3 construction building crafted at the Construction Workbench (Nocturne 2022-03-12, [EDD8bzILA2s 00:00:00](https://youtu.be/EDD8bzILA2s?t=0))
- World 1 Miscellaneous tab Overkill Stamp gives 10% more Overkill/Multi-Kill for all worlds (Nocturne 2022-03-12, [EDD8bzILA2s 00:03:38](https://youtu.be/EDD8bzILA2s?t=218))
<!-- CLAIMS:END -->
