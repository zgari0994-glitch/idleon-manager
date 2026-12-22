---
name: refinery
guide_written: 2026-12-22
description: Refinery: state, how it works, links, plan, today
---
# Refinery

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-3/refinery (guide L93)
- AutoReview: Refinery
- Planner: model/refinery.py
- Creator rows: 202
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Rank salts toward the next locked salt (7/9 unlocked) without starving gear crafts (Griffy 2026-10-04)"
coverage: sourced
ladder:
  - {tier: 1, target: "Fix AutoReview deficits: Red 39 (-164/cycle), Orange 29 (-236), Green 20 (-29), Purple 17 (-33)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Purple auto-refine off to rank toward the next salt; Red + Green auto off", source: "Griffy", date: "2026-10-04"}
  - {tier: 3, target: "Salt 8 then 9 unlocked (void-tier gear)", source: "Griffy", date: "2026-10-04"}
objective: {rung: 1, now: "4 salts in deficit, 7/9 unlocked", target: "0 deficits", eta_days: null}
check: {cadence: daily, who: "Autistastic", look_at: "auto-refine toggles, salt balance vs next rank cost"}
buffs:
  - {source: "Connected lab bonus triples refinery (Griffy 2026-10-16); Doot Omniphau AFK progress", world: 3, owned: null, now: null, next: null, owner: "Autistocat (lab)"}
triggers:
  - {when: "a salt goes to excess", then: "rank it up or let it feed the next tier"}
  - {when: "gear craft needs salts", then: "hold refining that salt until crafted"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Set auto-refine: Red off, Green off, Purple off; cover the Orange deficit first (largest)", stat: "salts", gain_pct: null, unblocks: ["armor_sets"], source: "Griffy 2026-10-04 N5yJ4-tZLbY 19:26", active_min: 2, wait_hr: null, cost: null, urgent: false}
```
<!-- GOAL:END -->

## How it works
- A full salt makes nothing until it's ranked. Combustion and synthesis keep running on the others.

## What matters at each stage
- Auto-refine off on red, green and purple (Griffy N5yJ4-tZLbY 00:19:26). Keep triggering the Throttle talent (Griffy yxgmoZQ59mY 00:21:13, newer than his 2025 'negligible' line).
- Sample the World 1 mob drops so it runs forever (Pulse 6JgdYbiEKus 00:04:06).

## What to skip
- Refining deep salts you need for gear before the craft is done (Griffy N5yJ4-tZLbY 00:18:56).

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Plan
- Live decision: `brain/review.yaml`.
## Today (written by the decision layer each pull)

<!-- STAGES:START -->
```yaml
# T252 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: 7 of 9 salts unlocked; ranks Redox 56, Explosive 40, Spontaneity 35, Dioxide 22, Purple 19, Nullo 16, Crosslink 5; every auto-refine at 0%
# FLAGS for spec review (ladder not changed): r1 deficits gone (runner refinery.json on 20261220T1548: 0 deficits, every unlocked salt "hold"); r1 rank numbers stale (Red 39 / Orange 29 / Green 20 / Purple 17 now 56 / 40 / 22 / 19); objective line stale
# Salt colours by index = my read (Redox red, Explosive orange, Dioxide green, Purple purple)
stages:
  - {stage: "Mid W7", label: "Clear salt deficits", note: "Ladder r1: AutoReview deficits on Red, Orange, Green, Purple; ranks read live, deficits come from the runner refinery result", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Redox rank", data: "account.refinery.salts.0.rank"}, {name: "Explosive rank", data: "account.refinery.salts.1.rank"}, {name: "Dioxide rank", data: "account.refinery.salts.3.rank"}, {name: "Purple rank", data: "account.refinery.salts.4.rank"}]}
  - {stage: "Late W7", label: "Auto-refine off: Red, Green, Purple", note: "Ladder r2: red and green auto-refine always off; purple off to rank toward the next salt", source: "Griffy 2026-10-04 N5yJ4-tZLbY 00:19:26", date: "2026-10-04",
     drivers: [{name: "Redox auto-refine %", data: "account.refinery.salts.0.autoRefinePercentage", target: 0}, {name: "Dioxide auto-refine %", data: "account.refinery.salts.3.autoRefinePercentage", target: 0}, {name: "Purple auto-refine %", data: "account.refinery.salts.4.autoRefinePercentage", target: 0}]}
  - {stage: "True Max", label: "Salt 8 then 9", note: "Ladder r3: push toward void salts as gear approaches void and troll tiers", source: "Griffy 2026-10-04 N5yJ4-tZLbY 00:17:53", date: "2026-10-04",
     drivers: [{name: "Propagated Salt (8) unlocked", data: "account.refinery.salts.7.unlocked", target: true}, {name: "Anionic Salt (9) unlocked", data: "account.refinery.salts.8.unlocked", target: true}, {name: "Crosslink rank (salt 7)", data: "account.refinery.salts.6.rank"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (171, newest first)
**38 claims are newer than the guide above: recheck it.**
### No date (never beats a dated claim)
- Basically booking refinery cogs collecting bubbles and doing Death Note at this point. (Griffy, [iMPdXEXMj7g 11:42:56](https://youtu.be/iMPdXEXMj7g?t=42176))
- Take second Bowman and second Squire to juice cogs; this also gives two abilities for finishing salt refinery cycles (Griffy, [MTn3MS1e1PU 10:54:36](https://youtu.be/MTn3MS1e1PU?t=39276))
- Late game push salts because lots of world 4 gear needs salts and endgame gear needs null salts which take ages (Griffy, [MTn3MS1e1PU 10:54:36](https://youtu.be/MTn3MS1e1PU?t=39276))
- Refinery cycles are S tier in the skull shop. (Griffy, [iMPdXEXMj7g 01:40:30](https://youtu.be/iMPdXEXMj7g?t=6030))
- Upgrade red salts first; limit explosive and blue and green salts levels; aim for perpetual motion (Griffy, [iMPdXEXMj7g 04:51:40](https://youtu.be/iMPdXEXMj7g?t=17500))
- Always want red salts and always print samples for refinery. (Griffy, [gCL9dimuHPs 04:30:35](https://youtu.be/gCL9dimuHPs?t=16235))
- Streamer says they need to keep printing red salts and need more of them. (Griffy, [Lt1hV8p84Oc 05:21:18](https://youtu.be/Lt1hV8p84Oc?t=19278))
- Critters should be focused on to push the refinery (Griffy, [FJTbm4zc3e0 04:41:33](https://youtu.be/FJTbm4zc3e0?t=16893))
- Needs ten for the Death Note; Refinery doing okay. (Griffy, [_nfvmtYPP8o 02:20:18](https://youtu.be/_nfvmtYPP8o?t=8418))
- Squire has salts up; plan to build Refinery with skulls; should have four salts. (Griffy, [_nfvmtYPP8o 02:26:32](https://youtu.be/_nfvmtYPP8o?t=8792))
- Now time to farm for red salts (Griffy, [Lt1hV8p84Oc 00:18:00](https://youtu.be/Lt1hV8p84Oc?t=1080))
- To get third food slot refine salts collect traps and delete ten cogs; trashing cogs gives merits. (Griffy, [_nfvmtYPP8o 07:02:16](https://youtu.be/_nfvmtYPP8o?t=25336))
- Use 3D print to fill refinery so refinery supply is strong (Griffy, [FJTbm4zc3e0 00:59:21](https://youtu.be/FJTbm4zc3e0?t=3561))
- Red and orange salts need to be added to the droplets; he will update the efficiency, public profile. (Griffy, [_nfvmtYPP8o 00:17:02](https://youtu.be/_nfvmtYPP8o?t=1022))
- Dedicate characters to refinery prints with traps for critters and stocked souls; other slots push alchemy bubbles to 10 million stacks (Griffy, [FJTbm4zc3e0 00:59:52](https://youtu.be/FJTbm4zc3e0?t=3592))
- You are ready to run lab on characters when your 3D prints can sustain your refinery (Griffy, [MTn3MS1e1PU 04:25:06](https://youtu.be/MTn3MS1e1PU?t=15906))
- Suggests dropping people in lab when you can sustain refinery; also chat suggested pushing world four zone by zone together. (Griffy, [u5UdasU9IuA 03:13:56](https://youtu.be/u5UdasU9IuA?t=11636))
- Efficiency not affected by refinery; upgrading salt costs more but gives more per cycle (Griffy, [iMPdXEXMj7g 04:51:40](https://youtu.be/iMPdXEXMj7g?t=17500))
- You only get XP when collecting bars from production and crafting items (Griffy, [iMPdXEXMj7g 05:31:42](https://youtu.be/iMPdXEXMj7g?t=19902))
- As soon as you reach World 3 and have materials start pumping refinery cycles to upgrade red salts faster. (Griffy, [iMPdXEXMj7g 01:43:16](https://youtu.be/iMPdXEXMj7g?t=6196))
- Plans to try Killroy at end of week for skulls to do refinery and push red salts. (Griffy, [MTn3MS1e1PU 10:51:31](https://youtu.be/MTn3MS1e1PU?t=39091))
- Currently working on refinery and cogs (Griffy, [Lt1hV8p84Oc 08:13:29](https://youtu.be/Lt1hV8p84Oc?t=29609))
- Says the forge is powered with green mushroom spore caps and they now have 1500 of them. (Griffy, [Lt1hV8p84Oc 07:32:03](https://youtu.be/Lt1hV8p84Oc?t=27123))
- Does not have null salts to craft gear; depends on getting yellow salts in time (Griffy, [MTn3MS1e1PU 11:41:14](https://youtu.be/MTn3MS1e1PU?t=42074))
- After world three roll Kilroy for refinery cycles (Griffy, [iMPdXEXMj7g 04:50:33](https://youtu.be/iMPdXEXMj7g?t=17433))
- Serrated Rex rings come at level 50 then full Amarok and Spiked Menace; then work on stamps alchemy bubbles refinery. (Griffy, [iMPdXEXMj7g 12:51:03](https://youtu.be/iMPdXEXMj7g?t=46263))
- Has 120 scorpions needs 500 which is too many (Griffy, [FJTbm4zc3e0 00:26:16](https://youtu.be/FJTbm4zc3e0?t=1576))
- Question whether to spend skulls on refinery cycles or time candy (Griffy, [_nfvmtYPP8o 03:55:49](https://youtu.be/_nfvmtYPP8o?t=14149))
- Leave Bowman at green mushroom spores to farm; start refinery since red salts needed ASAP (Griffy, [iMPdXEXMj7g 00:30:47](https://youtu.be/iMPdXEXMj7g?t=1847))
- Salts cost reduced and easier now with Killroy; used to need seven dementia pieces per void armor before nerf (Griffy, [FJTbm4zc3e0 00:49:07](https://youtu.be/FJTbm4zc3e0?t=2947))
- Reached 50k green spores; stamp collection strong but no silver pen yet. (Griffy, [_nfvmtYPP8o 01:34:19](https://youtu.be/_nfvmtYPP8o?t=5659))
- Should be able to get Killroy with some refinery (Griffy, [MTn3MS1e1PU 00:24:07](https://youtu.be/MTn3MS1e1PU?t=1447))
- Needs one giga frog horn found in refinery (Griffy, [u5UdasU9IuA 04:57:47](https://youtu.be/u5UdasU9IuA?t=17867))
- Gigafrogs hit for 45 against 36 defense but hemoglobin keeps it fine; farming horns for explosive salts, leaving others at walking sticks. (Griffy, [_nfvmtYPP8o 00:57:49](https://youtu.be/_nfvmtYPP8o?t=3469))
- Do an egg for looty candy, a ladle for looty, and three refinery cycles; rest refinery. (Griffy, [_nfvmtYPP8o 09:42:09](https://youtu.be/_nfvmtYPP8o?t=34929))
- Eventually needs explosive salts for Ezekian shrine and souls for 3D printer (Griffy, [iMPdXEXMj7g 00:31:18](https://youtu.be/iMPdXEXMj7g?t=1878))
- Silt skins are unlocked but cost more red salts than he has; need food and more red salts. (Griffy, [_nfvmtYPP8o 00:46:25](https://youtu.be/_nfvmtYPP8o?t=2785))
- He levelled the level-9 vial specifically because it gave more traps and critters then more upgrades and refinery (Griffy, [MTn3MS1e1PU 04:57:13](https://youtu.be/MTn3MS1e1PU?t=17833))
### 2026
- Player is just letting salts push; okay (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- One void radius print gave 15.1k green mushrooms and 293k spore caps; great for vials and green stacking and refinery (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Insufficient salts prevent leveling Poisonic towers, so he is building Boulder Rollers instead. (Griffy 2026-11-07, [__0_dvPFI_E 00:06:06](https://youtu.be/__0_dvPFI_E?t=366))
- Do a V-man speed run killing all reachable bosses then a G-mush print for tome and to infinitely set up refinery salt. (Pulse 2026-10-31, [6JgdYbiEKus 00:03:36](https://youtu.be/6JgdYbiEKus?t=216))
- Sample cereals lenses fibers from world one sandy pot sand giga frogs resource flies and whispy woods so refinery runs forever. (Pulse 2026-10-31, [6JgdYbiEKus 00:04:06](https://youtu.be/6JgdYbiEKus?t=246))
- Also sample flutes among main refinery resources. (Pulse 2026-10-31, [6JgdYbiEKus 00:04:37](https://youtu.be/6JgdYbiEKus?t=277))
- Secure refinery materials before other monster-drop samples. (Griffy 2026-10-28, [C2oiRVIpmq8 01:05:02](https://youtu.be/C2oiRVIpmq8?t=3902))
- Keep triggering the Divine Knight's refinery ability. (Griffy 2026-10-16, [yxgmoZQ59mY 00:21:13](https://youtu.be/yxgmoZQ59mY?t=1273))
- The connected Laboratory bonus triples Refinery production. (Griffy 2026-10-16, [yxgmoZQ59mY 01:01:48](https://youtu.be/yxgmoZQ59mY?t=3708))
- Push toward void salts as gear approaches void and then troll tiers. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:17:53](https://youtu.be/N5yJ4-tZLbY?t=1073))
- Decide whether to wait for a fourteen-thousand cycle or refine sooner to unlock deeper salts for gear. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:18:24](https://youtu.be/N5yJ4-tZLbY?t=1104))
- Leave salts unrefined until needed so downstream consumption does not consume armor materials before crafting. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:18:56](https://youtu.be/N5yJ4-tZLbY?t=1136))
- Always leave red and green auto-refine off; remember Christmas colors. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:19:26](https://youtu.be/N5yJ4-tZLbY?t=1166))
- Leave purple auto-refine off to rank it up toward unlocking void salt. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:19:26](https://youtu.be/N5yJ4-tZLbY?t=1166))
- Finish preparations before claiming characters so potential AFK procs benefit the relevant systems. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:30:10](https://youtu.be/N5yJ4-tZLbY?t=1810))
- Doot's Omniphau access lets AFK hours contribute refinery progress and speeds the salt push. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:17:53](https://youtu.be/N5yJ4-tZLbY?t=1073))
- He favors Family Guy for additional refinery speed. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:39:18](https://youtu.be/N5yJ4-tZLbY?t=2358))
- Refinery cycles C+, could be B. (Pulse 2026-09-25, [UrAwekQpjOE 00:41:11](https://youtu.be/UrAwekQpjOE?t=2471))
- Refinery cycle talent is high C tier: refinery stronger than sigils and fewer points but not as good as croc. (Pulse 2026-09-25, [UrAwekQpjOE 00:24:42](https://youtu.be/UrAwekQpjOE?t=1482))
- Brown three was B and went down to C+. (Pulse 2026-09-25, [UrAwekQpjOE 00:46:27](https://youtu.be/UrAwekQpjOE?t=2787))
- Refinery cycles are X faster; strong for its niche but not needed. (Pulse 2026-09-25, [UrAwekQpjOE 00:24:09](https://youtu.be/UrAwekQpjOE?t=1449))
- Enable blue salt production to reach green salts and support Poisonic Elder progression. (Griffy 2026-09-21, [KHuU392EW-4 00:42:29](https://youtu.be/KHuU392EW-4?t=2549))
- Hourly claims can give an extra hour across refinery but the proc is not guaranteed. (Griffy 2026-09-21, [KHuU392EW-4 01:01:05](https://youtu.be/KHuU392EW-4?t=3665))
- Precision power is okay for minmax with a huge refinery; not high on the tier list (Pulse 2026-09-20, [DWEVaYI4iWA 00:09:14](https://youtu.be/DWEVaYI4iWA?t=554))
- No rush to invest: third salt strength unknown and you still can't level it; no reason to do it now. (Pulse 2026-09-02, [oRTdKQdYJv0 00:05:08](https://youtu.be/oRTdKQdYJv0?t=308))
- Wind Walker generally prints refinery and monster materials. (Griffy 2026-08-03, [ypb7kpQov30 00:03:03](https://youtu.be/ypb7kpQov30?t=183))
- Divine Knight supports refinery progression for troll armor and Glimbo trades. (Griffy 2026-08-03, [ypb7kpQov30 00:10:09](https://youtu.be/ypb7kpQov30?t=609))
- Another Divine Knight supplies additional refinery progress and salts. (Griffy 2026-08-03, [ypb7kpQov30 00:14:14](https://youtu.be/ypb7kpQov30?t=854))
- Current prints cannot sustain refinery and alchemy needs; resampling is necessary even if tedious. (Griffy 2026-07-26, [RnnRamcdjQ0 00:15:48](https://youtu.be/RnnRamcdjQ0?t=948))
- Use 3D prints to sustain continuous refinery production. (Griffy 2026-07-19, [aUdMKlRf_v4 00:25:04](https://youtu.be/aUdMKlRf_v4?t=1504))
- Troll equipment requires substantial time spent producing salts. (Griffy 2026-07-19, [aUdMKlRf_v4 00:04:21](https://youtu.be/aUdMKlRf_v4?t=261))
- Panda doubles salts produced by refinery. (Griffy 2026-07-19, [8C9vFwK6bUg 00:27:08](https://youtu.be/8C9vFwK6bUg?t=1628))
- Salts are needed for level-thirteen vials and traps plus gear and tools so double production eases many progression gates. (Griffy 2026-07-19, [8C9vFwK6bUg 00:27:38](https://youtu.be/8C9vFwK6bUg?t=1658))
- Keep red and green running and rank them up rather than using autorefine. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:18:51](https://youtu.be/kD7KZ5zX6Ss?t=1131))
- Use Wind Walker and Voidwalker for refinery monster materials including spores and sand and eyes and wool. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:17:48](https://youtu.be/kD7KZ5zX6Ss?t=1068))
- Watch cycle sustainability and manually refine when production cannot keep up. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:19:21](https://youtu.be/kD7KZ5zX6Ss?t=1161))
- High refinery ranks substantially increase Divine Knight damage. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:19:21](https://youtu.be/kD7KZ5zX6Ss?t=1161))
- Prioritize refinery materials when sampling because shortages have already slowed salt production. (Griffy 2026-03-27, [0qlwJ8Qm-4w 00:06:10](https://youtu.be/0qlwJ8Qm-4w?t=370))
- Maintain early critter species including refinery Scorpies then put remaining traps on Pingies. (Griffy 2026-03-27, [0qlwJ8Qm-4w 00:11:59](https://youtu.be/0qlwJ8Qm-4w?t=719))
- Sample Spores and Gigafrog Horns and Pocket Sand and Floof and Cracked Glass and Contact Lenses for refinery inputs. (Griffy 2026-03-27, [0qlwJ8Qm-4w 00:17:02](https://youtu.be/0qlwJ8Qm-4w?t=1022))
- Salt shortages make refreshed refinery-material samples necessary. (Griffy 2026-03-10, [UGgnjvIRdms 00:14:48](https://youtu.be/UGgnjvIRdms?t=888))
- The new refinery tier cycles twice as slowly as the second tier. (Griffy 2026-02-21, [jvcxwsBebQI 00:05:36](https://youtu.be/jvcxwsBebQI?t=336))
- Research introduces Polymer Salts and a third refinery tier. (Griffy 2026-02-21, [jvcxwsBebQI 00:05:05](https://youtu.be/jvcxwsBebQI?t=305))
- Many players still struggle with refinery progression and lack troll gear even in world seven. (Griffy 2026-01-29, [Rr5KiEflTWE 00:07:08](https://youtu.be/Rr5KiEflTWE?t=428))
- Ordinary frogs supply the refinery so filtering them can be inconvenient without automatic collection. (Griffy 2026-01-29, [dliS5ZjijlA 02:13:14](https://youtu.be/dliS5ZjijlA?t=7994))
- Refinery is useful but does not merit the same tier as kills per kill. (Griffy 2026-01-29, [Rr5KiEflTWE 00:07:39](https://youtu.be/Rr5KiEflTWE?t=459))
- Refinery is used more broadly than sneaking. (Griffy 2026-01-29, [Rr5KiEflTWE 00:11:43](https://youtu.be/Rr5KiEflTWE?t=703))
- Salt locked means armor progression is blocked while waiting for refinery salts. (Griffy 2026-01-29, [dliS5ZjijlA 01:09:38](https://youtu.be/dliS5ZjijlA?t=4178))
- Refinery ballot adds refinery cycle speed. (Griffy 2026-01-29, [Rr5KiEflTWE 00:06:37](https://youtu.be/Rr5KiEflTWE?t=397))
- Take new Sandy Pot samples because refinery materials have run out. (Griffy 2026-01-15, [gPQrOK53BDI 00:19:28](https://youtu.be/gPQrOK53BDI?t=1168))
- Buy the refinery stamp when possible to boost refinery progress. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:21:32](https://youtu.be/Rh_Oj08oB8A?t=1292))
### 2025
- Avoid stalled refinery output and capped worship charge or breeding eggs. (Griffy 2025-12-27, [KZH_HUZf8rc 01:26:07](https://youtu.be/KZH_HUZf8rc?t=5167))
- Blue salts unlock Storm Caller and Cost Cruncher and support starting Trapper Drone. (Griffy 2025-12-27, [KZH_HUZf8rc 00:17:07](https://youtu.be/KZH_HUZf8rc?t=1027))
- New panda pet gives 2x refinery salts produced (Will309 2025-12-09, [YBh6oqQHouo 0:0](https://youtu.be/YBh6oqQHouo?t=0))
- Normally avoid manually refining salts as done here. (Griffy 2025-12-08, [jLXMoJ09P30 00:51:50](https://youtu.be/jLXMoJ09P30?t=3110))
- Gilded Cyclical Tubing triples refinery speed. (Griffy 2025-12-08, [jLXMoJ09P30 00:06:15](https://youtu.be/jLXMoJ09P30?t=375))
- Ranked up orange salts; could unlock blue salts but holding off, since upgrades may still need orange salt. (Griffy 2025-11-20, [GFmPSIRIPX4 00:19:11](https://youtu.be/GFmPSIRIPX4?t=1151))
- Build fire lobbers; boulder roller; crystal shrine needing gold bars. (Griffy 2025-11-17, [JZVtqVNk5DI 00:45:45](https://youtu.be/JZVtqVNk5DI?t=2745))
- Next character will be wizard; doing monster materials; Rolling Ramsay takes gigafrog horns to keep refinery going and bounce between two. (Griffy 2025-11-17, [JZVtqVNk5DI 00:05:10](https://youtu.be/JZVtqVNk5DI?t=310))
- Get gigafrog and forest fiber prints on this character because refinery is important. (Griffy 2025-11-14, [4nwsLYYOjtI 00:47:54](https://youtu.be/4nwsLYYOjtI?t=2874))
- Used the special refinery throttle talent with gigafrog horns to build the item, and Death Note. (Griffy 2025-11-14, [4nwsLYYOjtI 00:23:00](https://youtu.be/4nwsLYYOjtI?t=1380))
- First print was green mushrooms to keep refinery afloat. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:26:10](https://youtu.be/ws-p4VWnZBQ?t=1570))
- Never turn auto refine on for red salts or green salts; keep it off. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:20:32](https://youtu.be/ws-p4VWnZBQ?t=1232))
- Squire's refinery throttle talent skips refinery cycles; about 15 at level 100. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:24:06](https://youtu.be/ws-p4VWnZBQ?t=1446))
- Refinery is the biggest time gate; people talk of water locked (dense water) and salt locked (refinery). (Griffy 2025-11-11, [ws-p4VWnZBQ 00:20:01](https://youtu.be/ws-p4VWnZBQ?t=1201))
- Rank increases salts per 15-minute rotation and output speed but also costs more materials. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:22:04](https://youtu.be/ws-p4VWnZBQ?t=1324))
- Red salts use green mushroom spore caps and copper ore; bar fills to allow ranking up. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:20:32](https://youtu.be/ws-p4VWnZBQ?t=1232))
- Brown 3 more salt boosts refinery; situational as it helps early game salts but is less useful as refinery gets faster. (Griffy 2025-11-10, [GIs09k2bhkY 00:14:24](https://youtu.be/GIs09k2bhkY?t=864))
- Refinery salt merit is S tier; powering up salts is amazing and you will have enough salts to never worry again (Griffy 2025-04-29, [2uttzGUkj6o 00:17:23](https://youtu.be/2uttzGUkj6o?t=1043))
- Salts are one of the biggest bottlenecks so always be refining salts. (Griffy 2025-03-07, [LSpilc7jenU 00:08:09](https://youtu.be/LSpilc7jenU?t=489))
- Don't collect red salts early; let them rank up in the refinery. (Griffy 2025-03-07, [LSpilc7jenU 00:07:39](https://youtu.be/LSpilc7jenU?t=459))
- Rule of thumb: never early refine red and green salts; always rank them up first. (Griffy 2025-03-07, [LSpilc7jenU 00:08:09](https://youtu.be/LSpilc7jenU?t=489))
- Focus on getting prints that fill your refinery because being salt locked is one of the biggest early game soft locks for gear progression. (Griffy 2025-03-07, [LSpilc7jenU 00:01:00](https://youtu.be/LSpilc7jenU?t=60))
- Collecting salt when the power bar is full ranks it up to the next level. (Griffy 2025-03-07, [LSpilc7jenU 00:07:39](https://youtu.be/LSpilc7jenU?t=459))
- Each rank produces two times the amount of salts for the same time but needs more salts to level and more materials per salt. (Griffy 2025-03-07, [LSpilc7jenU 00:07:39](https://youtu.be/LSpilc7jenU?t=459))
- yes (Griffy 2025-01-02, [6Xx0tTVFLBE 00:08:47](https://youtu.be/6Xx0tTVFLBE?t=527))
### 2024
- Refinery needs mob resources like green mushrooms giger frogs sandy pots sheepie and thyme eyeballs for each salt; then other mob materials as needed. (Griffy 2024-12-07, [IYnjSm2ssxA 00:03:33](https://youtu.be/IYnjSm2ssxA?t=213))
- Beast Master doesn't benefit from resources so use as refinery printer with mob resources. (Griffy 2024-12-07, [IYnjSm2ssxA 00:03:03](https://youtu.be/IYnjSm2ssxA?t=183))
- Bingo square: rank 1000 on Red salt? Stark did not have it and needs to do better. (Griffy 2024-10-17, [x4_MMA9sNO4 00:05:41](https://youtu.be/x4_MMA9sNO4?t=341))
- No auto refine is fine for now but start ramping refinery up when heading into World 5 (Griffy 2024-10-06, [R3YZ6D-EHHE 00:19:04](https://youtu.be/R3YZ6D-EHHE?t=1144))
- Prepare for refinery so he does not fall behind (Griffy 2024-10-06, [R3YZ6D-EHHE 00:26:19](https://youtu.be/R3YZ6D-EHHE?t=1579))
- Never put red salts on auto refine; his refinery at 10% auto refined is bad. (Griffy 2024-09-01, [d3A2hYegsm4 00:11:17](https://youtu.be/d3A2hYegsm4?t=677))
- His refinery ranks are too high and messed up; they are at a level he can't keep up with. (Griffy 2024-09-01, [d3A2hYegsm4 00:11:17](https://youtu.be/d3A2hYegsm4?t=677))
- Crystal printer is top of S tier; needed for atom collider green stacking and monster prints for refinery (Griffy 2024-04-27, [25bteJumfjg 00:11:19](https://youtu.be/25bteJumfjg?t=679))
- Without crystal printer in early-mid game keeping the refinery going to get out of salt lick is astronomically harder (Griffy 2024-04-27, [25bteJumfjg 00:11:49](https://youtu.be/25bteJumfjg?t=709))
### 2023
- Divine Knight skilling jobs are refinery and construction and mining 3D prints and gaming (Griffy 2023-12-19, [XZWmzWC1_W4 00:01:02](https://youtu.be/XZWmzWC1_W4?t=62))
- Refiner talent triggers refinery cycles making refinery easier on Divine Knight (Griffy 2023-12-19, [XZWmzWC1_W4 00:01:02](https://youtu.be/XZWmzWC1_W4?t=62))
- Check refinery daily if ranking salts so you do not overcap and lose salt progression (Griffy 2023-11-20, [8mCjENh18nA 00:04:05](https://youtu.be/8mCjENh18nA?t=245))
- If not ranking salts set it to 10% auto claim and forget about it (Griffy 2023-11-20, [8mCjENh18nA 00:04:05](https://youtu.be/8mCjENh18nA?t=245))
- Rift 41 awards Construction Mastery which combines every building you've built into bonuses like refinery speed and damage percent and build speed percent. (Griffy 2023-04-30, [jEG9tXylVb8 00:00:00](https://youtu.be/jEG9tXylVb8?t=0))
- Only one option progresses and only Refinery and Printer are useful; others (Sailing Gaming Cooking Breeding) not helpful. (Nocturne 2023-03-12, [Bjn41i64gKc 00:12:46](https://youtu.be/Bjn41i64gKc?t=766))
### 2022
- If you enter World 4 and throw everyone into lab without a 3D printer funding your Refinery you get salt locked hard (Griffy 2022-12-06, [OCFMMBCcHsw 00:04:06](https://youtu.be/OCFMMBCcHsw?t=246))
- Never stop printing red salts; always upgrade red salts to highest rank possible and start ASAP (Griffy 2022-10-07, [eUKhDa1o1Ig 00:03:07](https://youtu.be/eUKhDa1o1Ig?t=187))
- Refinery is left of the wind table; have materials in storage and turn off to on to start making salts (Griffy 2022-10-07, [eUKhDa1o1Ig 00:02:36](https://youtu.be/eUKhDa1o1Ig?t=156))
- A refinery cycle is usually 15 minutes and later an hour and can be changed with the node (Griffy 2022-10-07, [eUKhDa1o1Ig 00:03:07](https://youtu.be/eUKhDa1o1Ig?t=187))
- Precision Power gives roughly 7% damage for every refinery rank you can upgrade (Nocturne 2022-09-21, [I-5m7sXh0e8 00:04:21](https://youtu.be/I-5m7sXh0e8?t=261))
- Daily: claim refinery scrap, cogs, level alchemy, level stamps. (Griffy 2022-06-09, [MF0MoLRc02U 00:05:10](https://youtu.be/MF0MoLRc02U?t=310))
- Redox Rates only works if salts are in storage chest (Nocturne 2022-06-05, [FSBItJJoBkE 00:15:28](https://youtu.be/FSBItJJoBkE?t=928))
- Left-hand switches select which combustions run in the next refining cycle and stay active until manually turned off (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:00:00](https://youtu.be/Ksw1ekzoEvI?t=0))
- Power Bar shows salts refined and max cap; fill it to 100% then click Refine to rank up the salt and raise multipliers (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:01:02](https://youtu.be/Ksw1ekzoEvI?t=62))
- Set auto refine to 0% so it never clicks Refine for you if you want to rank up that salt (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:02:13](https://youtu.be/Ksw1ekzoEvI?t=133))
- Keep Redox Salt refining rank higher than Explosive Salt so Explosive production continues at a constant pace (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:03:51](https://youtu.be/Ksw1ekzoEvI?t=231))
- Salts in output can be used in next cycles or the Construction Workbench but must be deposited to storage to be used for crafting (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:04:24](https://youtu.be/Ksw1ekzoEvI?t=264))
- World 3 Merit Shop bonus Refinery Salt Costs Don't Scale Beyond the Power Output is very important; 5 tiers starting from Explosive Salt onward (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:05:34](https://youtu.be/Ksw1ekzoEvI?t=334))
- Refinery Throttle still costs materials but is a great way to get more salts when stocking up (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:07:11](https://youtu.be/Ksw1ekzoEvI?t=431))
- Power per Cycle multiplier grows slower than component cost so higher ranks cost more materials per salt gained (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:03:16](https://youtu.be/Ksw1ekzoEvI?t=196))
- Maxing the Salt Lick refining speed bonus costs quite a lot of Explosive Salts (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:05:34](https://youtu.be/Ksw1ekzoEvI?t=334))
- At 160 talent points Refinery Throttle triggers 23 refinery cycles instead of 15 (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:07:11](https://youtu.be/Ksw1ekzoEvI?t=431))
- Clicking the wrench cycles how many salts you want before it automatically refines; he accidentally clicked it and lost 170000 salts (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:02:13](https://youtu.be/Ksw1ekzoEvI?t=133))
- Synthesis materials are on a 1 hour timer versus needing 4x as much for the combustion cycle (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:05:02](https://youtu.be/Ksw1ekzoEvI?t=302))
- Top of the Refinery shows time until the next combustion cycle when you gain your next batch of salts from refining (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:00:00](https://youtu.be/Ksw1ekzoEvI?t=0))
- Fuel Components show materials needed per cycle and how many you hold in storage; first Redox Salt costs 580 Spore Caps and 290 Copper Ore ranked up (base 10 and 5) (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:00:32](https://youtu.be/Ksw1ekzoEvI?t=32))
- Fuel Time is materials in storage chest divided by cost per cycle; example shows almost 40 days of refining (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:01:35](https://youtu.be/Ksw1ekzoEvI?t=95))
- Auto Refine sets how often the machine clicks refine automatically with options 0% 10% 25% 50% 75% or 90% (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:01:35](https://youtu.be/Ksw1ekzoEvI?t=95))
- View Rank button at top changes the display to show the rank of the current refining cycle (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:02:13](https://youtu.be/Ksw1ekzoEvI?t=133))
- Rank number is only a measurement but 3 multipliers increase with rank; at rank 15 component cost is 58x the base 10 giving 580 (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:02:44](https://youtu.be/Ksw1ekzoEvI?t=164))
- Power Cap multiplier rises as you gain salts requiring more before you can complete the next rank up (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:03:16](https://youtu.be/Ksw1ekzoEvI?t=196))
- Each salt must be ranked up individually by completing its power cycles (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:03:16](https://youtu.be/Ksw1ekzoEvI?t=196))
- Unlocking new salts costs an amount of the previous salt and each fuel component requires a set amount of salts (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:03:51](https://youtu.be/Ksw1ekzoEvI?t=231))
- Output Box is where the refinery deposits salts (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:03:51](https://youtu.be/Ksw1ekzoEvI?t=231))
- Salts in the storage chest can be used by the Refinery or the Construction Workbench as well (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:04:24](https://youtu.be/Ksw1ekzoEvI?t=264))
- Base combustion cycle timer is 15 minutes while the synthesis cycle is 1 hour (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:04:24](https://youtu.be/Ksw1ekzoEvI?t=264))
- Alchemy vial Red Malt increases base refining cycle speed; decent bonus as long as you have enough Red Salts to spend (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:05:02](https://youtu.be/Ksw1ekzoEvI?t=302))
- Third Salt Lick bonus increases refining speed by up to 20% per cycle (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:05:02](https://youtu.be/Ksw1ekzoEvI?t=302))
- The merit is not needed for Redox Salt since it applies from Explosive Salt and beyond (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:05:34](https://youtu.be/Ksw1ekzoEvI?t=334))
- World 4 Laboratory Gilded Cyclical Tubing allows refining 3x faster (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:06:05](https://youtu.be/Ksw1ekzoEvI?t=365))
- With the tubing combustion base goes from 15 to 5 minutes and synthesis from 1 hour to 20 minutes per cycle (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:06:40](https://youtu.be/Ksw1ekzoEvI?t=400))
- Squire's Refinery Throttle at 100 talent points triggers 15 refinery cycles automatically (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:06:40](https://youtu.be/Ksw1ekzoEvI?t=400))
- Refinery Throttle can be used every 20 hours (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:07:11](https://youtu.be/Ksw1ekzoEvI?t=431))
- Explosive example: without merit 18x needs 36 Redox for 12 Explosive; with merit 12x needs 24 Redox for 12 Explosive (Nocturne 2022-05-30, [Ksw1ekzoEvI 00:06:05](https://youtu.be/Ksw1ekzoEvI?t=365))
- Building Death Note requires Orange Salts from the Refinery and Forest Souls from Worship (Nocturne 2022-03-12, [EDD8bzILA2s 00:00:00](https://youtu.be/EDD8bzILA2s?t=0))
- RNG Voucher requires rank 10 from red salt refinery which takes a long time. (Griffy 2022-03-01, [CKVHIdMRYHs 00:03:04](https://youtu.be/CKVHIdMRYHs?t=184))
- First Hoggindaz quest: turn on the Refinery and cycle about an hour to get the required Redox Salt. (Nocturne 2022-02-19, [4Qy262MCpo4 00:00:00](https://youtu.be/4Qy262MCpo4?t=0))
<!-- CLAIMS:END -->
