---
name: greenstacks
guide_written: 2026-12-22
description: Greenstacks: state, how it works, links, plan, today
---
# Greenstacks

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistotle
- Toolbox: misc/storage (guide L184)
- AutoReview: Greenstacks, Endangered Greenstacks
- Planner: model/greenstacks.py
- Creator rows: 50
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # greenstack count -> AutoReview milestones, Equinox Dream, bingo
goal: "Push greenstack count on the closest items: 200, then 250, then Pulse's 400"
coverage: sourced
ladder:
  - {tier: 1, target: "200 greenstacks", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "250 greenstacks (Griffy bingo square 230+)", source: "AutoReview + Griffy", date: "2024-10-17"}
  - {tier: 3, target: "400 greenstacks", source: "Pulse", date: "2026-11-16"}
now_path: "storage.greenStacks|len"
objective: {rung: 1, now: 182, target: 200, eta_days: null}
check: {cadence: daily, who: "Autistotle", look_at: "storage.greenStacks count + closest items (model/greenstacks.py)"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Greenstack runs on the closest items (candy + skips)", stat: "greenstacks", gain_pct: null, unblocks: [], source: "Zack plan + Griffy Lt1hV8p84Oc 18:36", active_min: 30, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Sample annoying craft resources (Clam Work resource, frisbees) for easy stacks", stat: "greenstacks", gain_pct: null, unblocks: [], source: "Pulse 2026-10-31 6JgdYbiEKus 00:05:37", active_min: null, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Turn in Equinox Dream 29 (greenstack dream)", stat: "equinox", gain_pct: null, unblocks: [], source: "AutoReview", active_min: 2, wait_hr: null, cost: null, urgent: false}
# Griffy 2026-11-07: spending below 10M doesn't break a stack. Endangered greenstacks (item in a quest turn-in) are listed by AutoReview; protect list is model/protect.json.
```
<!-- GOAL:END -->

<!-- GUIDE (Claude, T273 2026-12-22: read this part; claims are at the bottom) -->
## Goal
- 400 (Pulse 2026-11-16 glvAam8Mol8 00:06:28). Live numbers: `model/batch2_review.py` greenstacks.

## How it works
- 10M of one item in storage. Spending below it later doesn't break the stack (Griffy __0_dvPFI_E 00:26:11).
- Shop stock refills daily and doesn't pile up. The W7 shop sells more than a full stack of two foods a day (Toolbox shopStock, same on every save since 12-18).

## What matters at each stage
- Here now: shop stacks first, they take clicks and no parked character. My read.
- Ordinary drops finish as a side effect of where people park. Don't park for one.

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Plan
- Live decision: `brain/review.yaml` (Greenstacks).

## Today (written by the decision layer each pull)

<!-- STAGES:START -->
```yaml
# T261 queue 96 stages block. Stage tag per row = my read (no creator names greenstack stages); rows from the approved GOAL ladder above
# Save 20261220T2226: 229 greenstacks (looty.greenStackedCount) of 472 stackable items
# FLAGS for spec review (ladder not changed): r1 passed (229 of 200); objective stale (182); now_path storage.greenStacks|len differs from the parser's looty.greenStackedCount (both 229 here)
stages:
  - {stage: "Late W6", label: "200 greenstacks", note: "Ladder r1", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Greenstacks", data: "account.looty.greenStackedCount", target: 200}]}
  - {stage: "Early W7", label: "250 greenstacks (Griffy bingo square 230+)", note: "Ladder r2", source: "Griffy", date: "2024-10-17",
     drivers: [{name: "Greenstacks", data: "account.looty.greenStackedCount", target: 250}]}
  - {stage: "Late W7", label: "400 greenstacks", note: "Ladder r3", source: "Pulse", date: "2026-11-16",
     drivers: [{name: "Greenstacks", data: "account.looty.greenStackedCount", target: 400}, {name: "Greenstackable items", data: "account.looty.greenstackableCount"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (61, newest first)
**14 claims are newer than the guide above: recheck it.**
### No date (never beats a dated claim)
- Real focus at the moment is green stacks. (Griffy, [Lt1hV8p84Oc 18:34:41](https://youtu.be/Lt1hV8p84Oc?t=66881))
- Green stacks have been the most important thing at the moment. (Griffy, [Lt1hV8p84Oc 18:36:42](https://youtu.be/Lt1hV8p84Oc?t=67002))
- Currently working on green stacks and trying to get 1 million spore kills (garbled). (Griffy, [Lt1hV8p84Oc 18:37:12](https://youtu.be/Lt1hV8p84Oc?t=67032))
- 10 million FMJ bullets is easy with forest fiber and fly printers and Maestro buff in about four hours. (Griffy, [iMPdXEXMj7g 01:57:43](https://youtu.be/iMPdXEXMj7g?t=7063))
- Green stack is 10 mil of an item in one stack and gives damage only if you have the lab buff. (Griffy, [MTn3MS1e1PU 10:06:44](https://youtu.be/MTn3MS1e1PU?t=36404))
- With enough multi-kill frisbees can be sampled which is only a flex (Griffy, [RGUWbDv4woI 02:12:54](https://youtu.be/RGUWbDv4woI?t=7974))
- Do not grind for green stacks in early world four; it is an endgame thing and Alchemy needs to be good first. (Griffy, [MTn3MS1e1PU 10:06:08](https://youtu.be/MTn3MS1e1PU?t=36368))
- Mayo only drops from the treasure hunt so you can only get one; need carry capacity for green stacks. (Griffy, [iMPdXEXMj7g 01:58:43](https://youtu.be/iMPdXEXMj7g?t=7123))
- Respawning boops with talent allowed green stacking quickly; was an oversight that got early fixed. (Griffy, [iMPdXEXMj7g 01:59:44](https://youtu.be/iMPdXEXMj7g?t=7184))
- Pre-set up all samples so he can start burning and turning 10 million stacks to pump out green stacks (Griffy, [gCL9dimuHPs 09:21:25](https://youtu.be/gCL9dimuHPs?t=33685))
- Working on green stacks now because a viewer doubts he can beat world five in a week (Griffy, [gCL9dimuHPs 09:20:25](https://youtu.be/gCL9dimuHPs?t=33625))
- Drop items for Looty so they register while progressing (Griffy, [L8cfVHUE1qQ 00:27:32](https://youtu.be/L8cfVHUE1qQ?t=1652))
- Not going for 10 million stacks yet (Griffy, [RGUWbDv4woI 01:55:33](https://youtu.be/RGUWbDv4woI?t=6933))
- Sleek shank costs spear gnarled staff wooden bow and thread; has about 9000 thread to spend or sell. (Griffy, [iMPdXEXMj7g 12:40:27](https://youtu.be/iMPdXEXMj7g?t=45627))
### 2026
- Green stacks doable: pots, keys, collectibles, purchasables and one or two missing statues still available. (Will309 2026-12-19, [L5kisKdeeIE 0:0](https://youtu.be/L5kisKdeeIE?t=0))
- Missing green stacks include shiny mobs, some pots, dairy, buyables and craftables; easy points. (Will309 2026-12-19, [L5kisKdeeIE 0:0](https://youtu.be/L5kisKdeeIE?t=0))
- 28 new items added to slab and green stack: 14 ores and their 14 bars. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Shiny week with Luminous Menagerie buffs let them hit anvil green stack and glimbo green stacks and a vial for the shiny frog. (Pulse 2026-12-06, [1x8mPyvI3RA 0:0](https://youtu.be/1x8mPyvI3RA?t=0))
- Quest items that drop only for that quest cannot be recovered after all characters progress past; gold rare items cannot be regained but bucklers can (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Some quest items cannot be farmed after every character finishes the quest. (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Pretty much every shiny critter has some use even if only for green stacking. (Pulse 2026-11-25, [P5GrP_nwnqA 0:0](https://youtu.be/P5GrP_nwnqA?t=0))
- First time shiny critters are in range to green stack all of them; many are in the millions now and this week can finish most in a day or two. (Pulse 2026-11-20, [NfjrxaFR91w 0:0](https://youtu.be/NfjrxaFR91w?t=0))
- Four hundred greenstacks should be achievable; the account needs fewer than twenty more for another shell. (Pulse 2026-11-16, [glvAam8Mol8 00:06:28](https://youtu.be/glvAam8Mol8?t=388))
- Work on green stacks for copper sample digits; account is close with probably easy ones missing. (Pulse 2026-11-12, [6sAjlzBW2sk 00:20:57](https://youtu.be/6sAjlzBW2sk?t=1257))
- He says spending below a greenstack does not break it. (Griffy 2026-11-07, [__0_dvPFI_E 00:26:11](https://youtu.be/__0_dvPFI_E?t=1571))
- Sampling annoying craft resources like frisbees is fun to get the green stack; otherwise sampling needs nothing extra. (Pulse 2026-10-31, [6JgdYbiEKus 00:05:37](https://youtu.be/6JgdYbiEKus?t=337))
- Fishing lures can be green stacked from Samurai Guardians using a few 24-hour time candies. (Griffy 2026-10-20, [twitch2906284198 00:10:29](https://youtu.be/twitch2906284198?t=629))
- Using time candy is much easier and saved days; he used several days of candy and the item got green stacked (Griffy 2026-10-20, [twitch2906284198 00:28:17](https://youtu.be/twitch2906284198?t=1697))
- Green stack count did not update until he clicked his storage (chat tip) (Griffy 2026-10-20, [twitch2906284198 00:28:50](https://youtu.be/twitch2906284198?t=1730))
- Needing 100 million will become easier soon; green stack maxing including 4 billion salts is totally possible (Griffy 2026-10-20, [twitch2906284198 00:31:51](https://youtu.be/twitch2906284198?t=1911))
- According to Toolbox Frogs is three times better than Samurais (Griffy 2026-10-20, [twitch2906284198 00:09:13](https://youtu.be/twitch2906284198?t=553))
- Good map to farm is Samurais; he likes Sams and is farming green stacks there; some say Frogs are better but he disagrees (Griffy 2026-10-20, [twitch2906284198 00:08:24](https://youtu.be/twitch2906284198?t=504))
- After seeing the progression numbers he agrees and may try Frogs tonight (Griffy 2026-10-20, [twitch2906284198 00:09:54](https://youtu.be/twitch2906284198?t=594))
- Green stacking tab 4 is not possible (Griffy 2026-10-20, [twitch2906284198 00:31:18](https://youtu.be/twitch2906284198?t=1878))
- He is not green stacking shiny critters yet and will wait a while. (Griffy 2026-10-20, [twitch2906229533 00:08:55](https://youtu.be/twitch2906229533?t=535))
- Fishing lures drop from Samurais not from the crystal mobs (Griffy 2026-10-20, [twitch2906284198 00:10:29](https://youtu.be/twitch2906284198?t=629))
- He could just use time candy to get the lure green stacks instead of farming them (Griffy 2026-10-20, [twitch2906284198 00:10:38](https://youtu.be/twitch2906284198?t=638))
- Slab shows green stack on lures and they do count toward it (Griffy 2026-10-20, [twitch2906284198 00:13:32](https://youtu.be/twitch2906284198?t=812))
- The shortcut moves in increments of 50 (toward 400) (Griffy 2026-10-20, [twitch2906284198 00:15:16](https://youtu.be/twitch2906284198?t=916))
- He can quickly get up to 1890 green stacks with several items like pendants and katana (Griffy 2026-10-20, [twitch2906284198 00:29:36](https://youtu.be/twitch2906284198?t=1776))
- They are close to max stacking everything (Griffy 2026-10-20, [twitch2906284198 00:32:06](https://youtu.be/twitch2906284198?t=1926))
- Consider exalting the vendor shop stamp because it is heavily time gated and exalting reduces that gate; gives free green stacks (Pulse 2026-10-16, [R2Tm1pY_1Ls 00:01:33](https://youtu.be/R2Tm1pY_1Ls?t=93))
- Unadulterated Banking Fury grants damage for each stackable storage item reaching ten million, explaining greenstacking's original importance. (Griffy 2026-10-16, [yxgmoZQ59mY 01:02:11](https://youtu.be/yxgmoZQ59mY?t=3731))
- Greenstacking candy would take years and be poor value; he considers it effectively impractical even with huge shop spending. (Griffy 2026-07-29, [_maMoJLg6YE 01:54:31](https://youtu.be/_maMoJLg6YE?t=6871))
- Greenstacks grant damage percentage. (Griffy 2026-07-29, [_maMoJLg6YE 01:55:02](https://youtu.be/_maMoJLg6YE?t=6902))
- Do not preserve quest items for greenstacks now; by the eleventh character one-hour candies make replacement materials easy. (Griffy 2026-07-26, [RnnRamcdjQ0 00:02:03](https://youtu.be/RnnRamcdjQ0?t=123))
- Ketchup and mustard from Picnic Stowaway quests can be green stacked; doing it on everybody locks you out of two green stacks (Will309 2026-04-19, [k4fRqxTvJbA 0:0](https://youtu.be/k4fRqxTvJbA?t=0))
- Locking yourself out of the two green stacks costs damage so don't purposely do so (Will309 2026-04-19, [k4fRqxTvJbA 0:0](https://youtu.be/k4fRqxTvJbA?t=0))
- Do not finish Stowaway's one-time quests on everyone or you lose two green stacks. (Will309 2026-04-19, [k4fRqxTvJbA 0:0](https://youtu.be/k4fRqxTvJbA?t=0))
- Ten million of one item forms a greenstack and provides damage when the relevant lab bonus is unlocked. (Griffy 2026-03-10, [UGgnjvIRdms 00:30:12](https://youtu.be/UGgnjvIRdms?t=1812))
- Greenstacking every shiny in one week is unrealistic because one stack takes at least thirty hours. (Griffy 2026-01-29, [dliS5ZjijlA 02:59:29](https://youtu.be/dliS5ZjijlA?t=10769))
### 2025
- Depositing all statues can destroy stored greenstacks. (Griffy 2025-12-08, [jLXMoJ09P30 00:58:00](https://youtu.be/jLXMoJ09P30?t=3480))
- A green stack is a world 4 mechanic: a 10 million stack of a unique item in storage gives a damage percent source. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:01:33](https://youtu.be/ws-p4VWnZBQ?t=93))
- Viewers suggest saving elemental sorcerer for green stacking quest items; he suggests skipping that suggestion thanks to world 7. (Griffy 2025-11-11, [ws-p4VWnZBQ 00:01:33](https://youtu.be/ws-p4VWnZBQ?t=93))
### 2024
- Bingo square: 230 plus green stacks. (Griffy 2024-10-17, [x4_MMA9sNO4 00:03:06](https://youtu.be/x4_MMA9sNO4?t=186))
- Green stacks boost your damage for each 10 million of a unique item you have in storage. (Griffy 2024-10-17, [x4_MMA9sNO4 00:03:06](https://youtu.be/x4_MMA9sNO4?t=186))
- Crystal printer is top of S tier; needed for atom collider green stacking and monster prints for refinery (Griffy 2024-04-27, [25bteJumfjg 00:11:19](https://youtu.be/25bteJumfjg?t=679))
- Top of the Bean Stock UI shows total golden food bonus listing all sources of golden food effect percent. (Griffy 2024-03-08, [pQYFdshhF5M 00:05:08](https://youtu.be/pQYFdshhF5M?t=308))
### 2023
- Atom collider threshold changed from 1 billion to 1.05 billion for bubbles costing 1 billion per upgrade; you keep your green stacks (Griffy 2023-01-20, [rIytBg7TX7w 00:02:03](https://youtu.be/rIytBg7TX7w?t=123))
### 2022
- Green stack 10 million of each unique item in storage to boost damage from the lab node unadulterated banking fury (Griffy 2022-12-06, [OCFMMBCcHsw 00:09:14](https://youtu.be/OCFMMBCcHsw?t=554))
- Unadulterated banking fury gives damage percent based on 10 million stacks (Griffy 2022-07-21, [KUN1a7SnUyQ 00:09:43](https://youtu.be/KUN1a7SnUyQ?t=583))
<!-- CLAIMS:END -->
