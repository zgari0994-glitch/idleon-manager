---
name: gaming
guide_written: 2026-12-22
description: Gaming: state, how it works, links, plan, today
---
# Gaming

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-5/gaming (guide L123)
- AutoReview: Gaming
- Planner: model/gaming.py
- Creator rows: 397
- Findings: none
- Checklist: [[gaming]]: daily check, fertilizer vs mutation vs imports, Royalty box path, Rat King vs saving for the next superbit, 5Q red bits (Duper page), an active-day plan, back burner but checked daily
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT synthesis 2026-11-28 batch 1 (claims DB, save 20261128T0256): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent       # back burner but checked daily
goal: "Bits up toward the next Superbits (27 of 72 owned), then Duper/Zuper; Snail and imports kept rolling"
coverage: partial       # method sourced; exact Superbits order not in claims (gap logged); audit 2026-11-28: 4 rungs dated Pulse/Griffy, rung 4 target 25 = 2024 bingo square (older)
ladder:
  - {tier: 1, target: "sprout time toward ~0.1s by pushing speed and base bit value about equally (Sprout Speed 528, Value 452)", source: "Pulse", date: "2026-11-07"}
  - {tier: 2, target: "next Superbits, 27 -> 28+ of 72 (extra bits matter while W7 Superbits are unfinished)", source: "Griffy 2026-02-14; Toolbox", date: "2026-11-28"}
  - {tier: 3, target: "Zuper Bits node: +25% lumi gains; takes substantial time", source: "Pulse 2026-10-16; Griffy 2026-02-21", date: "2026-10-16"}
  - {tier: 4, target: "Snail 14 -> 25", source: "Griffy (recommends Snail 2026-07-29; 25 is a 2024 bingo square)", date: "2024-10-17"}
objective: {rung: 2, now: 27, target: 28, eta_days: null}
check: {cadence: daily, who: "Autistastic", look_at: "log book, sprinkler, snail, mutation after each harvest, cheapest import"}
method:
  - {rule: "alternate growth-time and base-value upgrades; attempt mutations whenever possible", source: "Griffy", date: "2026-10-16"}
  - {rule: "collect one plant, upgrade, then collect the rest; sprinkler after full harvest", source: "Griffy", date: "2026-09-21"}
  - {rule: "imports: Autumn Squirrel strong, nuts mostly into plant growth; Elegant Seashell good for bits", source: "Griffy", date: "2026-11-07"}
  - {rule: "don't hard-focus Kitsune when other imports are much cheaper (older: 2026-10-04 keep pushing Kitsune)", source: "Griffy", date: "2026-11-07"}
  - {rule: "Nugget week: push nuggets, a main way to raise bit income (best nugget 37.2K)", source: "Pulse", date: "2026-11-11"}
  - {rule: "pellet doublers: Prisma + exalted stamp doublers are no-brainers; black star or two for the palette", source: "Pulse", date: "2026-11-12"}
buffs:
  - {source: "timed system: one line only (Meritocracy bits option when behind, Pulse 2026-11-05)", world: 5, owned: null, now: null, next: null, owner: "Autistastic"}
triggers:
  - {when: "a Superbits upgrade is affordable", then: "buy it before imports (my read)"}
  - {when: "Nugget event week", then: "push nuggets"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Daily: log book, sprinkler, snail, mutate after harvest", stat: "bits", gain_pct: null, unblocks: [], source: "Griffy 2023-11-20 + 2026-02-06", active_min: 3, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Alternate Sprout Speed / Sprout Value buys", stat: "bits/hr", gain_pct: null, unblocks: [], source: "Pulse 2026-11-07; Griffy 2026-10-16", active_min: 2, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Buy the cheapest of Autumn Squirrel / Elegant Seashell / Snail", stat: "bits", gain_pct: null, unblocks: [], source: "Griffy 2026-11-07", active_min: 1, wait_hr: null, cost: null, urgent: false}
```
<!-- GOAL:END -->

## How it works
- Palette bonuses are always on. The 4 seats only decide which colors gain levels (Pulse 1r5m4CvmZ-0 00:02:02).
- Black Stars can't be refunded. 3 of 3 are used (2 Light Cyan, 1 Creamy Orange).
- FIXED: the old card suggested Black Stars on Minty Blue and Offwhite (sprout speed, bits). Pulse says avoid exactly those (p_sdoTnpX6c).

## What matters at each stage
- Prisma (Violet) and Exalted (Honey Yellow) first, then build rate (Peachy Pink), then ballot (Orange Red) (Pulse WBhBkFer4bc 00:27:16, 00:27:47).
- Next Superbit is Slabby Research, about 99x short on 20261222T1325. Push levels in a palette or gaming week (glvAam8Mol8 00:07:23).

## What to skip
- Double statue and gold food colors past 100% (Pulse wL0qRyP7GGU 00:07:42).

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)

## Plan
- Live decision: `brain/review.yaml` (Gaming).

## Today (written by the decision layer each pull)

## History and lessons (moved from Project memory 2026-11-21; dated state is history, live data wins)
- 11-14: wants exact buy lists from live currency (what, how many levels, costs).

<!-- STAGES:START -->
```yaml
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: Sprout Speed 667, Sprout Value 553, sprout grow time 2,751s (45.85 min); 37 of 72 Superbits unlocked; cheapest locked is Lucky Snail (6e65 bits, 4.41e65 owned); Lumi Gainz (Zuper, 1.25x lumi) locked; Snail 18
# Superbits count has no single save path, so r2 drivers are bits owned + the cheapest locked Superbit (pick = my read, by cost)
# FLAGS for spec review (ladder not changed): r2 passed (37 Superbits, ladder 27 -> 28); objective stale (37, not 27); r1 "~0.1s" doesn't match the save scale (grow time 2,751s), no target set; r1 and r4 now-numbers stale (Speed 667 / Value 553, not 528 / 452; Snail 18, not 14)
stages:
  - {stage: "Late W6", label: "Sprout time down by pushing speed and base value about equally", note: "Ladder r1; alternate growth-time and base-value buys (Griffy 2026-10-16)", source: "Pulse 2026-11-07", date: "2026-11-07",
     drivers: [{name: "Sprout Speed level", data: "account.gaming.fertilizerUpgrades.1.level"}, {name: "Sprout Value level", data: "account.gaming.fertilizerUpgrades.0.level"}, {name: "Sprout grow seconds", data: "account.gaming.sproutGrowSeconds"}]}
  - {stage: "Early W7", label: "Next Superbits (extra bits matter while W7 Superbits are unfinished)", note: "Ladder r2", source: "Griffy 2026-02-14; Toolbox", date: "2026-11-28",
     drivers: [{name: "Bits owned", data: "account.gaming.bits"}, {name: "Lucky Snail unlocked (cheapest locked)", data: "account.gaming.superbitsUpgrades.28.unlocked"}]}
  - {stage: "Late W7", label: "Zuper Bits node: +25% lumi gains", note: "Ladder r3; takes substantial time", source: "Pulse 2026-10-16; Griffy 2026-02-21", date: "2026-10-16",
     drivers: [{name: "Lumi Gainz unlocked", data: "account.gaming.superbitsUpgrades.69.unlocked", target: true}]}
  - {stage: "Mid W7", label: "Snail 14 -> 25", note: "Ladder r4; 25 is a 2024 bingo square (older), Griffy recommends Snail 2026-07-29", source: "Griffy 2024-10-17", date: "2024-10-17",
     drivers: [{name: "Snail level", data: "account.gaming.snailLevel", target: 25}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (345, newest first)
**5 claims are newer than the guide above: recheck it.**
### No date (never beats a dated claim)
- Need to go get the Giga frog crystal one for sure to scale damage boost. (Griffy, [Lt1hV8p84Oc 08:44:18](https://youtu.be/Lt1hV8p84Oc?t=31458))
- Using all time candies now at current accuracy would not reach the end. (Griffy, [u5UdasU9IuA 09:02:29](https://youtu.be/u5UdasU9IuA?t=32549))
- Only candies of four hours or less can push areas; higher candies used for leveling got him from 64 to 70. (Griffy, [u5UdasU9IuA 07:44:10](https://youtu.be/u5UdasU9IuA?t=27850))
- Using all mini games for Megalodon only. (Griffy, [iMPdXEXMj7g 02:10:50](https://youtu.be/iMPdXEXMj7g?t=7850))
- Finishing current tasks then starting Megalodon attempts. (Griffy, [iMPdXEXMj7g 03:16:44](https://youtu.be/iMPdXEXMj7g?t=11804))
### 2026
- Fixed Magenta in Gaming Palette not giving its bonus; it had never worked. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- Magenta in the palette now works and gives extra king tokens per hour. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- Log's minigame skips up to about a day of gaming and resets with chemical, not daily. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Log minigame lets you skip gaming hours; doing well can skip about a day's worth. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Dupe procs from gaming garden and big bubble also affect the reset; chemicals affect it too. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Get crowns in Gaming; player already meets a challenge on one and can claim it today (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Use gaming weeks to push Super and Duper bits deeper. (Pulse 2026-12-02, [6qHdCZ4XcKE 0:0](https://youtu.be/6qHdCZ4XcKE?t=0))
- Another gaming week; players earlier in the mechanic could cash in the nugget gains made a few weeks ago. (Pulse 2026-12-02, [6qHdCZ4XcKE 0:0](https://youtu.be/6qHdCZ4XcKE?t=0))
- Good Black Star picks: Prisma, Exalt, build rate, ballot multi, artifact find and spelunking power. (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Good palette star targets: extra prisma percent extra exalt higher construction build rate and bonus ballot multiplier (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Avoid Black Stars on bits or sprout speed; they cannot be refunded. (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Palette black stars are very hard and expensive to get; wasting on extra bits or sprout growth speed is a major blow (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Racking crowns palette option does not work; misclicks at the bottom button are irreversible (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Rat King crowns palette did not work at this time. (Pulse 2026-11-29, [p_sdoTnpX6c 0:0](https://youtu.be/p_sdoTnpX6c?t=0))
- Biggest missed section (racking crowns 56?) can reach the 70s-80 range easily; a gaming mirror is coming next week. (Pulse 2026-11-28, [MJnPHGUgues 0:0](https://youtu.be/MJnPHGUgues?t=0))
- A very high gaming shell count paired with a low nugget count is a tell for auto clicking. (Pulse 2026-11-28, [fFfp36IB4Es 0:0](https://youtu.be/fFfp36IB4Es?t=0))
- Got MSA sailing super bit so raising tower defense power now affects sailing speed; 19% damage there (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Absolute Stardom makes summoning doublers from Gambit cavern in the world 5 hole give a multi; he'll double Seeing Red later. (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Villager XP is available at other monuments and elsewhere while gaming bits and bravery opals have fewer sources. He doesn't need more gaming bits so he picks opals. (Pulse 2026-11-21, [a48-3ATg1GI 0:0](https://youtu.be/a48-3ATg1GI?t=0))
- Wait for a palette week to push palette levels. (Pulse 2026-11-16, [glvAam8Mol8 00:07:23](https://youtu.be/glvAam8Mol8?t=443))
- Consider the powerful artifact-find bonus because this account still needs more artifacts. (Pulse 2026-11-16, [glvAam8Mol8 00:09:03](https://youtu.be/glvAam8Mol8?t=543))
- Ballet and Bureaucracy are current meta choices, making additional Ballet multiplier worth considering. (Pulse 2026-11-16, [glvAam8Mol8 00:09:10](https://youtu.be/glvAam8Mol8?t=550))
- The Spelunking Pound choice provides roughly four-times Spelunking Pound. (Pulse 2026-11-16, [glvAam8Mol8 00:08:54](https://youtu.be/glvAam8Mol8?t=534))
- He says Magenta has not worked since release. (Pulse 2026-11-16, [glvAam8Mol8 00:09:18](https://youtu.be/glvAam8Mol8?t=558))
- Use the ballot multiplier and likely Nugget week to consider pushing a low nugget. (Pulse 2026-11-15, [hSzyEAfqjMM 00:10:43](https://youtu.be/hSzyEAfqjMM?t=643))
- Bravery Gaming bits scale linearly. (Pulse 2026-11-13, [0DX3KPt_VlM 00:04:36](https://youtu.be/0DX3KPt_VlM?t=276))
- Strongly recommends picking up a black star or two for the gaming palette; first eight doubler placements are figured out. (Pulse 2026-11-12, [6sAjlzBW2sk 00:12:18](https://youtu.be/6sAjlzBW2sk?t=738))
- Prisma and exalt doublers are SSS tier no-brainers; account has both done. (Pulse 2026-11-12, [6sAjlzBW2sk 00:12:49](https://youtu.be/6sAjlzBW2sk?t=769))
- Gaming bits seems low for this account; work on it. (Pulse 2026-11-12, [6sAjlzBW2sk 00:21:28](https://youtu.be/6sAjlzBW2sk?t=1288))
- Bravery gives linear bonuses: mining efficiency (for prints) cooking speed villager EXP gaming bits bell ring and damage. (Pulse 2026-11-12, [6sAjlzBW2sk 00:04:08](https://youtu.be/6sAjlzBW2sk?t=248))
- Nuggets week in gaming; good time to push nugget up as a main way to massively increase bit income. (Pulse 2026-11-11, [IuEcS10Ay0k 00:00:00](https://youtu.be/IuEcS10Ay0k?t=0))
- General wisdom: two chemical plants then click the shovel. (Pulse 2026-11-11, [IuEcS10Ay0k 00:00:30](https://youtu.be/IuEcS10Ay0k?t=30))
- First half of nugget war overlaps with leftover Merit; expect a nugget gold rush. (Pulse 2026-11-11, [IuEcS10Ay0k 00:00:30](https://youtu.be/IuEcS10Ay0k?t=30))
- Snake god upgrades use gaming bits (Pulse 2026-11-09, [HBSm_S8tUEY 00:08:42](https://youtu.be/HBSm_S8tUEY?t=522))
- Completing additional quests builds the multiplier for Gaming bits. (Griffy 2026-11-07, [__0_dvPFI_E 00:06:59](https://youtu.be/__0_dvPFI_E?t=419))
- Elegant Seashell upgrades are a good way to improve bit gain. (Griffy 2026-11-07, [__0_dvPFI_E 00:08:00](https://youtu.be/__0_dvPFI_E?t=480))
- Push both speed and base bit price fairly equally; the end goal is to get the time number to about 0.1 or zero seconds. (Pulse 2026-11-07, [pj3l9w3oOp8 00:17:53](https://youtu.be/pj3l9w3oOp8?t=1073))
- When doing gaming do it from the World 5 town because it has a higher tick rate; elsewhere is much slower. (Pulse 2026-11-07, [pj3l9w3oOp8 00:18:23](https://youtu.be/pj3l9w3oOp8?t=1103))
- He favors spending most nuts on plant growth and illustrates the improvement with his current growth and sprout counts. (Griffy 2026-11-07, [__0_dvPFI_E 00:08:30](https://youtu.be/__0_dvPFI_E?t=510))
- He says focusing heavily on Kitsune was a mistake because other upgrades were much cheaper. (Griffy 2026-11-07, [__0_dvPFI_E 00:07:10](https://youtu.be/__0_dvPFI_E?t=430))
- Elegant Seashell increases bit gain when plants evolve; he believes planting also counts as evolution. (Griffy 2026-11-07, [__0_dvPFI_E 00:07:24](https://youtu.be/__0_dvPFI_E?t=444))
- Upgrading Elegant Seashell retroactively improves all accumulated evolution bonuses; his example gains seven percent from a one-point upgrade. (Griffy 2026-11-07, [__0_dvPFI_E 00:07:46](https://youtu.be/__0_dvPFI_E?t=466))
- He identifies Autumn Squirrel as a particularly strong Gaming import. (Griffy 2026-11-07, [__0_dvPFI_E 00:08:12](https://youtu.be/__0_dvPFI_E?t=492))
- Collected nuts can improve plant bit rewards or plant growth speed. (Griffy 2026-11-07, [__0_dvPFI_E 00:08:20](https://youtu.be/__0_dvPFI_E?t=500))
- Viewer regrets using a pet token on Coral Cave Guardian instead of Poppy when it dropped; gaming x3 matters more. (Pulse 2026-11-07, [pj3l9w3oOp8 00:26:32](https://youtu.be/pj3l9w3oOp8?t=1592))
- No reason to ever save bits in gaming unless doing weird button-pushing strategy; spend them as soon as you get them. (Pulse 2026-11-07, [pj3l9w3oOp8 00:17:23](https://youtu.be/pj3l9w3oOp8?t=1043))
- Early or mid game players should level gods with gaming bits while they are abundant; he agrees. (Pulse 2026-11-07, [pj3l9w3oOp8 00:37:46](https://youtu.be/pj3l9w3oOp8?t=2266))
- Not much to teach in gaming other than click harvest and click it a lot (Pulse 2026-11-05, [UAOXC4FBJas 00:01:01](https://youtu.be/UAOXC4FBJas?t=61))
- Meritocracy gives gaming bits instead of masterclass drop multi; useful for people behind to catch up especially the new zuper bit for Lumi gains which is expensive (Pulse 2026-11-05, [UAOXC4FBJas 00:01:01](https://youtu.be/UAOXC4FBJas?t=61))
- Next week's merit is gaming: click harvest all repeatedly for 7 days and hope a better merit comes up. (Pulse 2026-10-31, [6JgdYbiEKus 00:26:59](https://youtu.be/6JgdYbiEKus?t=1619))
- The new magni pet is strong but also use the gaming palette bright cyan and two black stars before complaining. (Pulse 2026-10-31, [_wJJ9siUFLk 00:28:44](https://youtu.be/_wJJ9siUFLk?t=1724))
- Unupgraded Kitsune greatly reduces bits, so faster growth must produce three times as many plants to compensate and requires babysitting. (Griffy 2026-10-28, [C2oiRVIpmq8 00:47:49](https://youtu.be/C2oiRVIpmq8?t=2869))
- Kitsune becomes strong later but is not ideal before obtaining its upgrades. (Griffy 2026-10-28, [C2oiRVIpmq8 00:47:25](https://youtu.be/C2oiRVIpmq8?t=2845))
- Kitsune accelerates sprouts and can only be enabled when the field has no plants. (Griffy 2026-10-28, [C2oiRVIpmq8 00:47:38](https://youtu.be/C2oiRVIpmq8?t=2858))
- Super Bits reduces the loss from the enemies leaking through, consuming only six in this attempt. (Griffy 2026-10-28, [C2oiRVIpmq8 01:24:09](https://youtu.be/C2oiRVIpmq8?t=5049))
- Gaming planet: Prisma bubble bonus for Violet and honey yellow for higher exalt stamp bonus; put two in each; do this and never look back. (Pulse 2026-10-21, [WBhBkFer4bc 00:27:16](https://youtu.be/WBhBkFer4bc?t=1636))
- Build rate is a massive multiplier needed for jellyfish and shrines; go for it third. (Pulse 2026-10-21, [WBhBkFer4bc 00:27:16](https://youtu.be/WBhBkFer4bc?t=1636))
- Ballot is the correct fourth pick; effectively extra 50% for him. (Pulse 2026-10-21, [WBhBkFer4bc 00:27:47](https://youtu.be/WBhBkFer4bc?t=1667))
- Most players should take bonus pal multiplier first; he took splonking pal which quadrupled his pal to 1e40. (Pulse 2026-10-21, [WBhBkFer4bc 00:27:47](https://youtu.be/WBhBkFer4bc?t=1667))
- Alternate growth-time and base-value upgrades, attempting mutations whenever possible. (Griffy 2026-10-16, [yxgmoZQ59mY 00:17:39](https://youtu.be/yxgmoZQ59mY?t=1059))
- The new plant evolution unlock is not currently needed at his stage. (Griffy 2026-10-16, [yxgmoZQ59mY 00:18:16](https://youtu.be/yxgmoZQ59mY?t=1096))
- New zuper bit node in gaming gives 25% extra lumi gains (Pulse 2026-10-16, [NEQ-qRLEfC4 00:09:16](https://youtu.be/NEQ-qRLEfC4?t=556))
- Palette is a big one; violet for Prisma income is something to go for without looking back (Pulse 2026-10-16, [wL0qRyP7GGU 00:06:09](https://youtu.be/wL0qRyP7GGU?t=369))
- Honey yellow for exalt stamp on the opposite side of palette is good; gave almost 4 million extra golden food capacity in Mason Jar (Pulse 2026-10-16, [wL0qRyP7GGU 00:06:40](https://youtu.be/wL0qRyP7GGU?t=400))
- 25 upgradeable menagerie bonuses include research EXP gain multi and gaming pellets and exotic market doublers and forge speed multi (Pulse 2026-10-16, [NEQ-qRLEfC4 00:01:01](https://youtu.be/NEQ-qRLEfC4?t=61))
- Don't bother with double gold food and drop statues palette doublers because they cap at 100 and will be shadow capped or maxed anyway (Pulse 2026-10-16, [wL0qRyP7GGU 00:07:42](https://youtu.be/wL0qRyP7GGU?t=462))
- A Superbits bonus gives a multiplier based on achievements; his 104 achievements produce twenty-one-times. (Griffy 2026-10-16, [yxgmoZQ59mY 00:16:13](https://youtu.be/yxgmoZQ59mY?t=973))
- Miniature Soul Apparatus unlocks bonuses based on highest tower-defense waves. (Griffy 2026-10-16, [yxgmoZQ59mY 00:18:01](https://youtu.be/yxgmoZQ59mY?t=1081))
- Miniature Soul Apparatus can give Sailing and shrine-leveling bonuses. (Griffy 2026-10-16, [yxgmoZQ59mY 00:18:13](https://youtu.be/yxgmoZQ59mY?t=1093))
- The unlocked bonus adds five tower-defense health, increasing the baseline from five to ten. (Griffy 2026-10-16, [yxgmoZQ59mY 00:18:22](https://youtu.be/yxgmoZQ59mY?t=1102))
- Superbits eventually progresses to Duperbits and Zuperbits. (Griffy 2026-10-16, [yxgmoZQ59mY 00:18:40](https://youtu.be/yxgmoZQ59mY?t=1120))
- He deprioritizes the forty-percent obol-stat bonus because he lacks relevant obols to benefit from it. (Griffy 2026-10-16, [yxgmoZQ59mY 00:18:29](https://youtu.be/yxgmoZQ59mY?t=1109))
- One new Zooperbit upgrade to buy in gaming (Pulse 2026-10-16, [NEQ-qRLEfC4 00:02:33](https://youtu.be/NEQ-qRLEfC4?t=153))
- Prisma bonus is shadow capped at 4x currently but this has been broken through a few times (Pulse 2026-10-16, [wL0qRyP7GGU 00:06:09](https://youtu.be/wL0qRyP7GGU?t=369))
- He observes achievement unlocks increasing the multiplier by 0.03, while expressing uncertainty whether every unlock does so. (Griffy 2026-10-16, [yxgmoZQ59mY 00:17:18](https://youtu.be/yxgmoZQ59mY?t=1038))
- It briefly intersects ribbon week which is the best time to pop golden stopwatches; do it now if you have time. (Pulse 2026-10-15, [Ub4rZe7SKdI 00:04:06](https://youtu.be/Ub4rZe7SKdI?t=246))
- Doubling Prisma is juicy, with an extra 14 50 percent mentioned. (Pulse 2026-10-14, [NlppEKJNCZM 00:18:19](https://youtu.be/NlppEKJNCZM?t=1099))
- High exalted stamp is really amazing; mega nut good; ribbon chance strong; extra gold food drop monster statue; extra tokens for rad niche but good. (Pulse 2026-10-14, [NlppEKJNCZM 00:18:51](https://youtu.be/NlppEKJNCZM?t=1131))
- Prioritize gaming feed-back nodes: sprout growth and multiplier, spelunking power, artifact chance, extra dust and pallet luck; critters not so much. (Pulse 2026-10-14, [NlppEKJNCZM 00:19:21](https://youtu.be/NlppEKJNCZM?t=1161))
- Five new doublers: summoning doublers, black stars for gaming pellets, organic labels for exotic market, and one for each research game. (Pulse 2026-10-14, [NlppEKJNCZM 00:01:31](https://youtu.be/NlppEKJNCZM?t=91))
- Assumes black stars for gaming pellets are the names of doublers in the gaming pellet area. (Pulse 2026-10-14, [NlppEKJNCZM 00:05:04](https://youtu.be/NlppEKJNCZM?t=304))
- He has an infographic on best gaming pellet nodes; the new one is pretty awful for jelly operator; Prisma will be up there. (Pulse 2026-10-14, [NlppEKJNCZM 00:18:19](https://youtu.be/NlppEKJNCZM?t=1099))
- Keep increasing gaming progress toward Kitsune. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:30:10](https://youtu.be/N5yJ4-tZLbY?t=1810))
- Finish preparations before claiming characters so potential AFK procs benefit the relevant systems. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:30:10](https://youtu.be/N5yJ4-tZLbY?t=1810))
- Kitsune substantially increases speed but comes with a large penalty. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:30:41](https://youtu.be/N5yJ4-tZLbY?t=1841))
- Golden Sprinkler helps push Gaming faster but does not solve storage shortages. (Griffy 2026-09-27, [GgGwaPlW90M 00:39:48](https://youtu.be/GgGwaPlW90M?t=2388))
- Picasso Gaming gets A tier, upgraded to A+ along with stamina regen after adding plus grades. (Pulse 2026-09-25, [UrAwekQpjOE 00:33:25](https://youtu.be/UrAwekQpjOE?t=2005))
- Gaming pallet was S and A+ today. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:34](https://youtu.be/UrAwekQpjOE?t=2914))
- Gaming palette talent is a five pointer; strong, scales decently, not as strong as cards, min A tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:32:54](https://youtu.be/UrAwekQpjOE?t=1974))
- Picasso Gaming makes all bonuses from gaming palette colors 2.25x higher; palette has many good things like mossy green (cell damage) and prisma bonus. (Pulse 2026-09-25, [UrAwekQpjOE 00:32:24](https://youtu.be/UrAwekQpjOE?t=1944))
- New gaming palette node Mossy green gives extra damage; level 56 gives only 7% but take all damage (Pulse 2026-09-22, [s5M5dcdwXc4 00:08:13](https://youtu.be/s5M5dcdwXc4?t=493))
- Collect one plant then upgrade before collecting more to improve returns; he did not follow that sequence here. (Griffy 2026-09-21, [KHuU392EW-4 00:17:06](https://youtu.be/KHuU392EW-4?t=1026))
- After harvesting all plants use the sprinkler to repopulate the garden. (Griffy 2026-09-21, [KHuU392EW-4 01:12:23](https://youtu.be/KHuU392EW-4?t=4343))
- Kitsune Container is a later important import costing the displayed 1.5Q. (Griffy 2026-09-21, [KHuU392EW-4 01:13:23](https://youtu.be/KHuU392EW-4?t=4403))
- Add some gaming speed and increase returns before large AFK claims. (Griffy 2026-09-21, [KHuU392EW-4 00:17:06](https://youtu.be/KHuU392EW-4?t=1026))
- Cactus can evolve nearby plants within its radius to the next tier for more bits. (Griffy 2026-09-21, [KHuU392EW-4 00:55:54](https://youtu.be/KHuU392EW-4?t=3354))
- Blossom gives double rewards when picked and five-times gaming XP. (Griffy 2026-09-21, [KHuU392EW-4 00:56:25](https://youtu.be/KHuU392EW-4?t=3385))
- More Bits improves gaming bits. (Griffy 2026-09-21, [KHuU392EW-4 01:03:47](https://youtu.be/KHuU392EW-4?t=3827))
- Gamer at Heart gives AFK claims a chance to award gaming progress. (Griffy 2026-09-21, [KHuU392EW-4 01:07:19](https://youtu.be/KHuU392EW-4?t=4039))
- Half-Open Box unlocks a sprinkler through gaming imports. (Griffy 2026-09-21, [KHuU392EW-4 01:11:23](https://youtu.be/KHuU392EW-4?t=4283))
- Golden Sprinkler costs 425 gems and grants 30% charge preservation; further purchases multiply that chance by 1.15. (Griffy 2026-09-21, [KHuU392EW-4 01:11:53](https://youtu.be/KHuU392EW-4?t=4313))
- Buying Golden Sprinkler instantly unlocks the sprinkler if it was unavailable. (Griffy 2026-09-21, [KHuU392EW-4 01:11:53](https://youtu.be/KHuU392EW-4?t=4313))
- The sprinkler instantly regrows sprouts. (Griffy 2026-09-21, [KHuU392EW-4 01:11:53](https://youtu.be/KHuU392EW-4?t=4313))
- Spaded Box unlocks digging for gold nuggets. (Griffy 2026-09-21, [KHuU392EW-4 01:12:23](https://youtu.be/KHuU392EW-4?t=4343))
- Only the largest nugget found affects the bit multiplier. (Griffy 2026-09-21, [KHuU392EW-4 01:12:53](https://youtu.be/KHuU392EW-4?t=4373))
- His rapid nugget progress uses thousands of saved hours and should not be expected on a normal account. (Griffy 2026-09-21, [KHuU392EW-4 01:14:27](https://youtu.be/KHuU392EW-4?t=4467))
- Undying passion and other gaming talents have diminishing returns; not strong supers; only for turbo minimax of bits (Pulse 2026-09-20, [DWEVaYI4iWA 00:10:14](https://youtu.be/DWEVaYI4iWA?t=614))
- King of the Remembered and Bitty Litty (bit gain from gaming level) did not work when supered before the fix (Pulse 2026-09-20, [DWEVaYI4iWA 00:00:31](https://youtu.be/DWEVaYI4iWA?t=31))
- Mossy green palette now gives cell damage based on level; at level 16 he gets 4%. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Mossy green in the palette adds Jelly cell damage; level it even if already unlocked. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Mossy green palette bonus now works and boosts all cell damage in jelly operator (Pulse 2026-09-18, [1r5m4CvmZ-0 00:02:02](https://youtu.be/1r5m4CvmZ-0?t=122))
- Palette bonuses do not need to be selected; they are always active (Pulse 2026-09-18, [1r5m4CvmZ-0 00:02:02](https://youtu.be/1r5m4CvmZ-0?t=122))
- Rat wrecking crowns are significant; player is at 47 and could reach about 90 during gaming week for around 200 points. (Pulse 2026-09-04, [ofuB4YV8gkM 00:25:16](https://youtu.be/ofuB4YV8gkM?t=1516))
- Unlocking ranking is not as important as unlocking tiny cogs. (Pulse 2026-09-02, [oRTdKQdYJv0 00:19:21](https://youtu.be/oRTdKQdYJv0?t=1161))
- Divine Knight provides decent gaming bonuses. (Griffy 2026-08-03, [ypb7kpQov30 00:09:39](https://youtu.be/ypb7kpQov30?t=579))
- For the first palette week put everything on purple and push hard; he will pursue crowns during that push. (Griffy 2026-07-29, [_maMoJLg6YE 01:38:51](https://youtu.be/_maMoJLg6YE?t=5931))
- Neon Tree is useful for palette luck. (Griffy 2026-07-29, [_maMoJLg6YE 01:10:08](https://youtu.be/_maMoJLg6YE?t=4208))
- Snail is his recommendation for improving gaming gains. (Griffy 2026-07-29, [_maMoJLg6YE 01:58:43](https://youtu.be/_maMoJLg6YE?t=7123))
- Keep Kitsune on; he considers it nearly necessary for palettes. (Griffy 2026-07-29, [_maMoJLg6YE 05:44:40](https://youtu.be/_maMoJLg6YE?t=20680))
- Prioritize palettes for extra bits and growth speed including Minty Blue and the named board and mustard palettes plus Magenta and Off-White. (Griffy 2026-07-29, [_maMoJLg6YE 01:09:36](https://youtu.be/_maMoJLg6YE?t=4176))
- Crowns represent a large part of his Tome score. (Griffy 2026-07-29, [_maMoJLg6YE 01:11:42](https://youtu.be/_maMoJLg6YE?t=4302))
- With Poppy and the relevant bonuses palette week multiplies palette luck by ten and reduces upgrade odds requirements. (Griffy 2026-07-29, [_maMoJLg6YE 01:11:10](https://youtu.be/_maMoJLg6YE?t=4270))
- Sometimes using fewer than all four palette slots is better. (Griffy 2026-07-29, [_maMoJLg6YE 01:11:42](https://youtu.be/_maMoJLg6YE?t=4302))
- Koifish multiplies gaming bits by one hundred and speeds progress. (Griffy 2026-07-19, [8C9vFwK6bUg 00:30:12](https://youtu.be/8C9vFwK6bUg?t=1812))
- With ample stamina run the first spelunking map deeply using stamina potions and rotate three-character groups for snail mail. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:44:50](https://youtu.be/kD7KZ5zX6Ss?t=2690))
- Metal Detector helps obtain larger nuggets. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:21:57](https://youtu.be/kD7KZ5zX6Ss?t=1317))
- The account has strong early gaming progression but is bottlenecked by snail. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:44:20](https://youtu.be/kD7KZ5zX6Ss?t=2660))
- One level in the relevant upgrade enables snail-mail drops from spelunking. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:56:37](https://youtu.be/kD7KZ5zX6Ss?t=3397))
- No More Praying grants a fraction of all prayer bonuses without curses. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:29:34](https://youtu.be/kD7KZ5zX6Ss?t=1774))
- Two super bits help: one less Minehead mine, and double sushi bucks. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Improve base bit production and sprout capacity while approaching level twenty for more unlocks. (Griffy 2026-03-10, [UGgnjvIRdms 00:51:38](https://youtu.be/UGgnjvIRdms?t=3098))
- Save fertilizer for later key pushes rather than using it impatiently during the early stage. (Griffy 2026-03-10, [UGgnjvIRdms 00:51:38](https://youtu.be/UGgnjvIRdms?t=3098))
- Fungi grants triple bits but no gaming experience. (Griffy 2026-03-10, [UGgnjvIRdms 00:51:08](https://youtu.be/UGgnjvIRdms?t=3068))
- Bonsai gains a stronger evolution multiplier than ordinary plants. (Griffy 2026-03-10, [UGgnjvIRdms 00:51:08](https://youtu.be/UGgnjvIRdms?t=3068))
- Unlocking new plant types improves the Logbook multiplier. (Griffy 2026-03-10, [UGgnjvIRdms 00:51:08](https://youtu.be/UGgnjvIRdms?t=3068))
- Completing Zuper Bits will take substantial time. (Griffy 2026-02-21, [jvcxwsBebQI 00:03:04](https://youtu.be/jvcxwsBebQI?t=184))
- Research unlocks Zuper Bits and a new higher bit type. (Griffy 2026-02-21, [jvcxwsBebQI 00:02:34](https://youtu.be/jvcxwsBebQI?t=154))
- Rat King unlocks the Royale or crown plant. (Griffy 2026-02-21, [jvcxwsBebQI 00:02:34](https://youtu.be/jvcxwsBebQI?t=154))
- Gaming gains a Magenta palette. (Griffy 2026-02-21, [jvcxwsBebQI 00:10:14](https://youtu.be/jvcxwsBebQI?t=614))
- The update adds further Duper Bits and Gambit and cavern-five content. (Griffy 2026-02-21, [jvcxwsBebQI 00:09:13](https://youtu.be/jvcxwsBebQI?t=553))
- Rat King supplies crown currency and chemicals and Log can affect crown acquisition. (Griffy 2026-02-21, [jvcxwsBebQI 00:03:04](https://youtu.be/jvcxwsBebQI?t=184))
- Each plant can receive a crown that grants a bit multiplier. (Griffy 2026-02-21, [jvcxwsBebQI 00:03:04](https://youtu.be/jvcxwsBebQI?t=184))
- Another paid companion provides a hundredfold gaming-bit multiplier. (Griffy 2026-02-21, [jvcxwsBebQI 00:12:18](https://youtu.be/jvcxwsBebQI?t=738))
- Extra bits help World Seven players still progressing Superbits even before Duper Bits or late palettes. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:01:34](https://youtu.be/Ks4F_wrmVRA?t=94))
- The option increases chance rather than levels and its exact additive-versus-multiplicative behavior remains uncertain. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:11:49](https://youtu.be/Ks4F_wrmVRA?t=709))
- The gaming option multiplies all gaming bits. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:01:34](https://youtu.be/Ks4F_wrmVRA?t=94))
- The snail-mail option multiplies the chance to receive double daily mail. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:07:42](https://youtu.be/Ks4F_wrmVRA?t=462))
- Attempt research after each harvest rather than stockpiling large DNA quantities for diminishing chance improvements. (Griffy 2026-02-06, [vddJMeFmq3k 00:25:38](https://youtu.be/vddJMeFmq3k?t=1538))
- Save Bottled Wind and fertilizer for later focused pushes rather than using them immediately. (Griffy 2026-02-06, [vddJMeFmq3k 00:34:20](https://youtu.be/vddJMeFmq3k?t=2060))
- Harvesting sprouts provides DNA for researching new plant mutations. (Griffy 2026-02-06, [vddJMeFmq3k 00:25:06](https://youtu.be/vddJMeFmq3k?t=1506))
- Repeatedly claim and attempt mutations to brute force new species. (Griffy 2026-01-29, [Rr5KiEflTWE 00:21:26](https://youtu.be/Rr5KiEflTWE?t=1286))
- Never vote for the DNA species chance ballot; it belongs in F tier. (Griffy 2026-01-29, [Rr5KiEflTWE 00:21:56](https://youtu.be/Rr5KiEflTWE?t=1316))
- Even DNA chance for chemicals is preferable to additive class XP. (Griffy 2026-01-29, [Rr5KiEflTWE 00:24:31](https://youtu.be/Rr5KiEflTWE?t=1471))
- Farming no longer boosts gaming speed after a fix. (Griffy 2026-01-29, [dliS5ZjijlA 02:30:32](https://youtu.be/dliS5ZjijlA?t=9032))
- The farming bonus now boosts gaming evolution chance rather than speed. (Griffy 2026-01-29, [dliS5ZjijlA 02:31:02](https://youtu.be/dliS5ZjijlA?t=9062))
- Nugget ballot increases golden nuggets found using the shovel. (Griffy 2026-01-29, [Rr5KiEflTWE 00:02:34](https://youtu.be/Rr5KiEflTWE?t=154))
- DNA ballot multiplies new species chance when using DNA. (Griffy 2026-01-29, [Rr5KiEflTWE 00:21:26](https://youtu.be/Rr5KiEflTWE?t=1286))
- Metal Detector enables large golden nugget gains. (Griffy 2026-01-29, [Rr5KiEflTWE 00:23:59](https://youtu.be/Rr5KiEflTWE?t=1439))
- The speaker describes low chemical mutation odds and garbled boosted percentages. (Griffy 2026-01-29, [Rr5KiEflTWE 00:21:56](https://youtu.be/Rr5KiEflTWE?t=1316))
- The multiplicative nugget bonus helps newer players who have few instant shovel procs. (Griffy 2026-01-29, [Rr5KiEflTWE 00:03:04](https://youtu.be/Rr5KiEflTWE?t=184))
- Buy one Golden Sprinkler eventually but it is not an urgent priority. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:16:56](https://youtu.be/Rh_Oj08oB8A?t=1016))
- Lava Sprout purchases are reasonable for gaming. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:17:26](https://youtu.be/Rh_Oj08oB8A?t=1046))
- The gaming tutorial requires three garden upgrades and gaming is Divine Knight's specialty. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:21:32](https://youtu.be/Rh_Oj08oB8A?t=1292))
- Save quest rewarded Bottled Wind and Gaming Fertilizer for later. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:21:32](https://youtu.be/Rh_Oj08oB8A?t=1292))
- Always buy another sprout slot when affordable. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:26:06](https://youtu.be/Rh_Oj08oB8A?t=1566))
- Balance bit yield and growth speed upgrades with an early preference for faster growth. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:26:06](https://youtu.be/Rh_Oj08oB8A?t=1566))
- Save fertilizer because it provides far more value after gaming bonuses improve. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:28:08](https://youtu.be/Rh_Oj08oB8A?t=1688))
- Invest in Bitty Litty on the skilling preset for account wide bits per gaming level. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:29:11](https://youtu.be/Rh_Oj08oB8A?t=1751))
- Level ten gaming unlocks genetics and new plant types. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:27:38](https://youtu.be/Rh_Oj08oB8A?t=1658))
- Do not buy Gaming Fertilizer. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:17:26](https://youtu.be/Rh_Oj08oB8A?t=1046))
- Later gaming can regenerate an entire twenty plant garden almost instantly. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:26:36](https://youtu.be/Rh_Oj08oB8A?t=1596))
- Active waiting does not speed sailing; gaming is the main actively operated world five skill. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:46:42](https://youtu.be/Rh_Oj08oB8A?t=2802))
- The speaker tentatively describes one QQ as the conversion threshold to a green bit. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:27:06](https://youtu.be/Rh_Oj08oB8A?t=1626))
- The speaker describes green bits converting to red and red to purple at one QQ each. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:27:38](https://youtu.be/Rh_Oj08oB8A?t=1658))
- The level 999 placeholder upgrade is described as awaiting the world seven release. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:24:05](https://youtu.be/Rh_Oj08oB8A?t=1445))
- Harvest sprouts for bits and spend bits to upgrade the garden. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:21:01](https://youtu.be/Rh_Oj08oB8A?t=1261))
- The initial garden holds three sprouts while twenty slots are achievable and twenty two require advanced endgame progress. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:23:34](https://youtu.be/Rh_Oj08oB8A?t=1414))
- Bits are the main currency used throughout gaming. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:24:05](https://youtu.be/Rh_Oj08oB8A?t=1445))
- Some alchemy bubbles consume bits but their costs scale quickly. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:24:35](https://youtu.be/Rh_Oj08oB8A?t=1475))
- Early garden upgrades improve bit yield and growth cycle speed and maximum sprout count. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:25:05](https://youtu.be/Rh_Oj08oB8A?t=1505))
- Collecting each unique plant evolution once increases the logbook multiplier. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:28:08](https://youtu.be/Rh_Oj08oB8A?t=1688))
- Divine Knight can roll matching gaming progress on AFK claims but not candy claims. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:28:40](https://youtu.be/Rh_Oj08oB8A?t=1720))
- The gaming AFK talent only triggers from that character's claims. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:28:40](https://youtu.be/Rh_Oj08oB8A?t=1720))
- Thousand Hours Played increases shared gaming XP and every character has the same gaming level. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:29:11](https://youtu.be/Rh_Oj08oB8A?t=1751))
- Plants have a chance to evolve each growth cycle and higher evolutions award more bits. (Griffy 2026-01-08, [Rh_Oj08oB8A 00:25:05](https://youtu.be/Rh_Oj08oB8A?t=1505))
### 2025
- Gaming is a World Five skill. (Griffy 2025-12-08, [jLXMoJ09P30 00:26:34](https://youtu.be/jLXMoJ09P30?t=1594))
- Yellow 5 stops the metal detector nugget from resetting when you miss a personal best; a must because the gaming palette needs many bits. (Griffy 2025-11-10, [GIs09k2bhkY 00:03:03](https://youtu.be/GIs09k2bhkY?t=183))
- Green 6 doubles all gaming palette color bonuses (prisma exalted stamps skill efficiency growth speed double statue and gold food); a yes. (Griffy 2025-11-10, [GIs09k2bhkY 00:22:36](https://youtu.be/GIs09k2bhkY?t=1356))
- Super bits (duper bits) are accessed once you get the second boss in gaming (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Second-cave clam lore unlocks super bits giving a new page of modifiers in gaming (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Super bits improve amber per run, energy per run, passive amber gain and the auto button (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Palette colors sprouts; colors affect sprout growth speed; skill efficiency; construction rate; colors can level up (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Gaming sprouts grow slower depending on crop scientist; more a bug fix (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Rocky boba vial is a gaming bits multiplier that juices gaming setup (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
### 2024
- Second improvement, bell clean per hour, is levelled with mithril ore; the third, more ring per hour, uses gaming bits and multiplies with the first. (Nocturne 2024-11-29, [WxZMzlfPB1s 00:43:11](https://youtu.be/WxZMzlfPB1s?t=2591))
- Fourth improvement raises bell ping per hour using harp notes; the fifth raises ring per hour based on atoms. (Nocturne 2024-11-29, [WxZMzlfPB1s 00:43:41](https://youtu.be/WxZMzlfPB1s?t=2621))
- MSA miniature soul apparatus gives extra bonuses based on your highest waves obtained from gaming. (Griffy 2024-10-30, [licmpceAPIc 00:08:25](https://youtu.be/licmpceAPIc?t=505))
- Bingo square: snail level 25. (Griffy 2024-10-17, [x4_MMA9sNO4 00:06:15](https://youtu.be/x4_MMA9sNO4?t=375))
- Golden foods: girl cheese nuggets for base stats; kebabs for damage percent; golden cake for drop rarity (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:06:07](https://youtu.be/H_KxJ0Mzv7w?t=367))
- Sitting in world 5 town turns the 5-second plant respawn interval into 1 second because it refreshes faster there. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:06:07](https://youtu.be/gWnmQ6u_2oY?t=367))
- Isotope Discovery super bit for 90q red bits gives bonuses plus 10, so boron bubbles go to 70 instead of 50, an extra 40 bubbles a day. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:06:07](https://youtu.be/gWnmQ6u_2oY?t=367))
- Real sweat is getting chemical plants fast, the time candies of gaming, which refresh shovel and increase nugget sizes. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:06:37](https://youtu.be/gWnmQ6u_2oY?t=397))
- Gaming is slow until world 6 farming; crop depot bonus with about 120+ crops increases gaming evolution chance, actually gaming speed. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:05:36](https://youtu.be/gWnmQ6u_2oY?t=336))
- With 120+ crops while running Kitsune, plants respawn on a 5-second interval so you can spam harvest all. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:05:36](https://youtu.be/gWnmQ6u_2oY?t=336))
- Extra 40 alchemy bubbles a day is significant with Larry procs. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:06:07](https://youtu.be/gWnmQ6u_2oY?t=367))
- Extreme players do 1-second intervals to get millions of golden nuggets and purple bits, a tier above red bits, requiring constant attention; gaming not finished yet. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:06:37](https://youtu.be/gWnmQ6u_2oY?t=397))
- Winds lantern can double all summoning winner bonuses (not displayed); pick up as soon as you can though fairly late in Jade Emporium. (Nocturne 2024-06-02, [nm8jjcf_LAM 00:33:22](https://youtu.be/nm8jjcf_LAM?t=2002))
- Lava sprouts worth buying and top of the pack; gaming is huge (Griffy 2024-04-27, [25bteJumfjg 00:27:10](https://youtu.be/25bteJumfjg?t=1630))
- Gaming fertilizer skips 8 hours of gaming and restocks daily; four for 920 gems (Griffy 2024-04-27, [25bteJumfjg 00:16:56](https://youtu.be/25bteJumfjg?t=1016))
- Crop depot gives gaming evolution chance bonus for evolving gaming plants. (Nocturne 2024-03-29, [kO0SEfN7fRY 00:01:34](https://youtu.be/kO0SEfN7fRY?t=94))
- Science pin helps gaming chance and science paintbrush gives more critters per trap (not yet unlocked). (Nocturne 2024-03-29, [kO0SEfN7fRY 00:33:26](https://youtu.be/kO0SEfN7fRY?t=2006))
- Hungry for gold is really good with bean stock unlocked in world six otherwise based on golden food owned; last priority of tab two (Nocturne 2024-03-09, [6fMTZLYHLuM 00:04:06](https://youtu.be/6fMTZLYHLuM?t=246))
- Golden bean stock from Jade Emporium gives total damage accuracy and max health; worth picking up in world 6 (Nocturne 2024-03-09, [6fMTZLYHLuM 00:22:32](https://youtu.be/6fMTZLYHLuM?t=1352))
### 2023
- Divine Knight skilling jobs are refinery and construction and mining 3D prints and gaming (Griffy 2023-12-19, [XZWmzWC1_W4 00:01:02](https://youtu.be/XZWmzWC1_W4?t=62))
- Daily gaming: use your log use sprinkler water and check your snail for upgrades (Griffy 2023-11-20, [8mCjENh18nA 00:05:36](https://youtu.be/8mCjENh18nA?t=336))
- Metal detector gives percent nugget size increase for every failed nugget that isn't your personal best. (Griffy 2023-10-12, [15ho7-MpZHA 00:03:33](https://youtu.be/15ho7-MpZHA?t=213))
- Bit by Bit gives percent more bits earned in gaming; costs dandelion logs. (Griffy 2023-08-17, [C2NnNlefhBc 00:05:38](https://youtu.be/C2NnNlefhBc?t=338))
- Gamer at Heart gives 13.6 percent chance at level 128 for equal gaming time on AFK claim; lowest C tier; never use over sailor at heart (Griffy 2023-07-22, [XEaYf2w0roc 00:07:13](https://youtu.be/XEaYf2w0roc?t=433))
- You cannot cheese mail with chemical plant or log to progress time. (Griffy 2023-04-30, [jEG9tXylVb8 00:04:07](https://youtu.be/jEG9tXylVb8?t=247))
- Update adds super bits with bonuses to bits per achievement and mobile stat increaser and library checkouts and plant evolutions. (Griffy 2023-04-30, [jEG9tXylVb8 00:03:06](https://youtu.be/jEG9tXylVb8?t=186))
- New gaming box The Immortal Snail is a late game grind. (Griffy 2023-04-30, [jEG9tXylVb8 00:04:07](https://youtu.be/jEG9tXylVb8?t=247))
- Cooking speed bonus seems a separate multiplier as he tripled his cooking speed. (Griffy 2023-04-30, [jEG9tXylVb8 00:04:07](https://youtu.be/jEG9tXylVb8?t=247))
- A new super bit called MSA totalizer (miniature soul apparatus) is the easy totem made from the automation arm in construction in World 3. (Griffy 2023-04-30, [jEG9tXylVb8 00:03:06](https://youtu.be/jEG9tXylVb8?t=186))
- MSA totalizer gives more bonuses for your highest wave in Tower Defense; overkilling your TD score is worth it. (Griffy 2023-04-30, [jEG9tXylVb8 00:03:36](https://youtu.be/jEG9tXylVb8?t=216))
- Tower Defense score rewards damage percent and sailing speed and cooking speed. (Griffy 2023-04-30, [jEG9tXylVb8 00:03:36](https://youtu.be/jEG9tXylVb8?t=216))
- Immortal Snail unlocks a new gaming currency called mail based on a daily reset with its own independent timer. (Griffy 2023-04-30, [jEG9tXylVb8 00:04:07](https://youtu.be/jEG9tXylVb8?t=247))
- Works like Maple Story Star Force: a success chance to gain a star that decreases as you upgrade and a percent chance to reset progress. (Griffy 2023-04-30, [jEG9tXylVb8 00:04:07](https://youtu.be/jEG9tXylVb8?t=247))
- Broken Controller requires unlocking pouring and scoring zero points; the point controller is in gaming imports far right (Griffy 2023-04-03, [WsVRT090aPo 00:02:31](https://youtu.be/WsVRT090aPo?t=151))
- Merit shop gives more XP for gaming sailing and divinity to progress faster (Griffy 2023-04-03, [WsVRT090aPo 00:01:00](https://youtu.be/WsVRT090aPo?t=60))
- Tasks include distance sailing upgrading boats farming plants getting a bigger nugget and slab gaming (Griffy 2023-04-03, [WsVRT090aPo 00:00:30](https://youtu.be/WsVRT090aPo?t=30))
- Goharut blessing gives sailing speed; spending Gaming pixels on it is one of the best things for high-end Sailing. (Nocturne 2023-03-12, [Bjn41i64gKc 00:12:14](https://youtu.be/Bjn41i64gKc?t=734))
- Snehebatu blessing gives about 2% Divinity gain per level costing Gaming pixels; can be maxed decently into Gaming for 200% total. (Nocturne 2023-03-12, [Bjn41i64gKc 00:06:21](https://youtu.be/Bjn41i64gKc?t=381))
- Pet Arena now has a high performance mode that greatly reduces lag, so mobile and PC players can reach wave 200 without long waits. (Griffy 2023-02-24, [8wuOUCcyWHA 00:00:00](https://youtu.be/8wuOUCcyWHA?t=0))
- Gaming box pong minigame now officially implemented, so it gives the bit multiplier; before you could play it without a multi. (Griffy 2023-02-24, [8wuOUCcyWHA 00:02:03](https://youtu.be/8wuOUCcyWHA?t=123))
- Gaming Evergreen plant gave a flat rate bug; it now gives a randomized bit amount as intended. (Griffy 2023-02-24, [8wuOUCcyWHA 00:02:03](https://youtu.be/8wuOUCcyWHA?t=123))
- If checking Gaming every hour or two spend about as much on Growth Cycle as on base value. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:02:47](https://youtu.be/J8k9B2TfTxE?t=167))
- If checking only every day or two put much less into Growth Cycle. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:03:20](https://youtu.be/J8k9B2TfTxE?t=200))
- Evolve chance is more important than overall Growth Cycle. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:05:54](https://youtu.be/J8k9B2TfTxE?t=354))
- Two special plants matter for harvest order: Voraci and Cactus. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:09:37](https://youtu.be/J8k9B2TfTxE?t=577))
- Harvest leaves around the Cacti to give best chance of new plants near them. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:09:37](https://youtu.be/J8k9B2TfTxE?t=577))
- Harvest farther Cacti first to upgrade a Cactus so it reaches further plants. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:10:39](https://youtu.be/J8k9B2TfTxE?t=639))
- Unlock the Shovel and check back as frequently as possible. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:12:15](https://youtu.be/J8k9B2TfTxE?t=735))
- This works even when claiming just 1 hour of AFK gains. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:19:04](https://youtu.be/J8k9B2TfTxE?t=1144))
- Voraci combines really well with the Cactus. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:05:24](https://youtu.be/J8k9B2TfTxE?t=324))
- Harvesting order matters before you use the Harvest All button. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:01:02](https://youtu.be/J8k9B2TfTxE?t=62))
- Kitsune Roxie needs checking every 30 minutes to an hour. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:09:07](https://youtu.be/J8k9B2TfTxE?t=547))
- You do not gain Acorns until you click the Squirrel at least once when you log in. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:12:47](https://youtu.be/J8k9B2TfTxE?t=767))
- Kitsune Rock is not very useful while AFK but beneficial if online or checking frequently. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:13:48](https://youtu.be/J8k9B2TfTxE?t=828))
- A few Divinity Statues require Gaming Pixels to upgrade. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:17:29](https://youtu.be/J8k9B2TfTxE?t=1049))
- Not useful with days of time; do not claim more than about a day of AFK with Roxie active. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:19:36](https://youtu.be/J8k9B2TfTxE?t=1176))
- Do not focus on the Roxie if you cannot check the game frequently. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:09:07](https://youtu.be/J8k9B2TfTxE?t=547))
- Harvest Voraci first (Nocturne 2023-02-23, [J8k9B2TfTxE 00:09:37](https://youtu.be/J8k9B2TfTxE?t=577))
- If nothing is near the Cactus harvest further ones to benefit most from the Cactus. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:10:07](https://youtu.be/J8k9B2TfTxE?t=607))
- After Voraci grows new leaves (Nocturne 2023-02-23, [J8k9B2TfTxE 00:10:07](https://youtu.be/J8k9B2TfTxE?t=607))
- After special plants are handled (Nocturne 2023-02-23, [J8k9B2TfTxE 00:10:39](https://youtu.be/J8k9B2TfTxE?t=639))
- Check back as frequently as you can for Nuggets (Nocturne 2023-02-23, [J8k9B2TfTxE 00:11:44](https://youtu.be/J8k9B2TfTxE?t=704))
- Spend Acorns on more Pixels rather than plant growth (Nocturne 2023-02-23, [J8k9B2TfTxE 00:12:47](https://youtu.be/J8k9B2TfTxE?t=767))
- The last mutation will have an even worse unlock chance than the 7th. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:04:22](https://youtu.be/J8k9B2TfTxE?t=262))
- While active you gain fewer Pixels per plant (Nocturne 2023-02-23, [J8k9B2TfTxE 00:14:18](https://youtu.be/J8k9B2TfTxE?t=858))
- Roxie gives fewer Bits (Nocturne 2023-02-23, [J8k9B2TfTxE 00:19:36](https://youtu.be/J8k9B2TfTxE?t=1176))
- These artifacts are late game (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:55](https://youtu.be/J8k9B2TfTxE?t=1015))
- Later mutations need more splices; at 7th mutation with 400 splices he has only about 3% chance. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:04:22](https://youtu.be/J8k9B2TfTxE?t=262))
- Main goal in Gaming is generating Pixels as a currency for other parts of the game. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:00:00](https://youtu.be/J8k9B2TfTxE?t=0))
- Most Pixels go back into Gaming to upgrade the various multipliers. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:00:00](https://youtu.be/J8k9B2TfTxE?t=0))
- Plants are grown on the main screen and harvested to generate Gaming Pixels. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:00:00](https://youtu.be/J8k9B2TfTxE?t=0))
- Each plant type has different bonuses; these come from the mutations. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:00:32](https://youtu.be/J8k9B2TfTxE?t=32))
- The plant counter shows current plants grown and the maximum plants for your game board. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:00:32](https://youtu.be/J8k9B2TfTxE?t=32))
- Pixels can be spent in Gaming itself and also in Alchemy and Divinity. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:01:02](https://youtu.be/J8k9B2TfTxE?t=62))
- Logbook gives a Pixel multiplier for each plant discovered and each of its 4 levels. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:01:36](https://youtu.be/J8k9B2TfTxE?t=96))
- Base value multiplies all other multipliers including imports and mutations. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:02:47](https://youtu.be/J8k9B2TfTxE?t=167))
- Plants can only evolve 4 times; at 1.74 hours he reaches max growth cycle in under a day. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:03:20](https://youtu.be/J8k9B2TfTxE?t=200))
- Mutations unlock new plant types; which plant grows is random and cannot be influenced. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:03:51](https://youtu.be/J8k9B2TfTxE?t=231))
- Fungi gives 4 Pixels when picked but no Gaming EXP. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:04:54](https://youtu.be/J8k9B2TfTxE?t=294))
- Bonsai gives more Pixels per evolution. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:04:54](https://youtu.be/J8k9B2TfTxE?t=294))
- Blossom gives more Pixels and more Gaming EXP. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:04:54](https://youtu.be/J8k9B2TfTxE?t=294))
- Cactus instantly increases Growth Cycle of nearby plants; higher cactus evolution triggers more cycles. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:04:54](https://youtu.be/J8k9B2TfTxE?t=294))
- Harvesting a Voraci has a chance to instantly grow a new plant. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:04:54](https://youtu.be/J8k9B2TfTxE?t=294))
- Berry Bush gives 7x more Pixels and more Gaming EXP. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:05:24](https://youtu.be/J8k9B2TfTxE?t=324))
- One section increases the chance to evolve with each Growth Cycle. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:05:24](https://youtu.be/J8k9B2TfTxE?t=324))
- Dirty Shovel is the second import and unlocks the Golden Nugget. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:06:57](https://youtu.be/J8k9B2TfTxE?t=417))
- More Shovel upgrades raise the chance of bigger Nuggets by increasing the minimum value. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:06:57](https://youtu.be/J8k9B2TfTxE?t=417))
- Autumn Squirrel is the third import and gathers Acorns. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:07:27](https://youtu.be/J8k9B2TfTxE?t=447))
- Spending Pixels on the Squirrel finds more Acorns and makes upgrading easier. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:08:00](https://youtu.be/J8k9B2TfTxE?t=480))
- Seashell gives more Pixels per Rank and ranks up by evolving plants while active on the board. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:08:00](https://youtu.be/J8k9B2TfTxE?t=480))
- Kitsune Roxie makes plants grow faster but give fewer Pixels; good if checking often. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:08:35](https://youtu.be/J8k9B2TfTxE?t=515))
- AFK or AFK boosts give more Water Droplets. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:11:13](https://youtu.be/J8k9B2TfTxE?t=673))
- Using the Sprinkler spends droplets and grows plants equal to the number of droplets. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:11:13](https://youtu.be/J8k9B2TfTxE?t=673))
- Dirty Shovel is a base-level multiplier. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:11:44](https://youtu.be/J8k9B2TfTxE?t=704))
- Squirrel is a passive Acorn generator; more import upgrades give more Acorns. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:12:47](https://youtu.be/J8k9B2TfTxE?t=767))
- The Rock can only be toggled on or off while the board is completely cleared. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:13:48](https://youtu.be/J8k9B2TfTxE?t=828))
- Divine Knight talent Undying Passion gives chance of Gaming progress when claiming AFK gains. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:17:29](https://youtu.be/J8k9B2TfTxE?t=1049))
- Divine Knight talent 1000 Hours Played gives more overall Gaming EXP. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:17:29](https://youtu.be/J8k9B2TfTxE?t=1049))
- Divine Knight talent Bitty Litty gives more Bits gained. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:18:00](https://youtu.be/J8k9B2TfTxE?t=1080))
- Linked bonus gives account-wide Gaming plant growth speed based on Divinity level (Nocturne 2023-02-23, [J8k9B2TfTxE 00:17:29](https://youtu.be/J8k9B2TfTxE?t=1049))
- Water Droplet (Nocturne 2023-02-23, [J8k9B2TfTxE 00:00:32](https://youtu.be/J8k9B2TfTxE?t=32))
- Evolve chance starts around 10% and rises slowly; 70 levels in he gained only 6%. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:05:54](https://youtu.be/J8k9B2TfTxE?t=354))
- Imports tab unlocks Sprinkler (Nocturne 2023-02-23, [J8k9B2TfTxE 00:06:25](https://youtu.be/J8k9B2TfTxE?t=385))
- Each Sprinkler upgrade reduces recharge time by 1%; cost scales relatively slowly. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:06:25](https://youtu.be/J8k9B2TfTxE?t=385))
- Maximum Nugget value is always possible even at low levels (Nocturne 2023-02-23, [J8k9B2TfTxE 00:07:27](https://youtu.be/J8k9B2TfTxE?t=447))
- Acorns are spent on two multipliers: base Pixels and plant growth rate (Nocturne 2023-02-23, [J8k9B2TfTxE 00:07:27](https://youtu.be/J8k9B2TfTxE?t=447))
- Each Seashell upgrade gives 1% more per Rank. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:08:35](https://youtu.be/J8k9B2TfTxE?t=515))
- Cacti evolve all plants around them (Nocturne 2023-02-23, [J8k9B2TfTxE 00:10:39](https://youtu.be/J8k9B2TfTxE?t=639))
- Golden Sprinkler from the Gem Shop gives a chance not to spend Water Droplets (Nocturne 2023-02-23, [J8k9B2TfTxE 00:11:13](https://youtu.be/J8k9B2TfTxE?t=673))
- Away 1 hour gives one Nugget to harvest (Nocturne 2023-02-23, [J8k9B2TfTxE 00:11:44](https://youtu.be/J8k9B2TfTxE?t=704))
- Each Golden Nugget is random with a chance of higher levels (Nocturne 2023-02-23, [J8k9B2TfTxE 00:12:15](https://youtu.be/J8k9B2TfTxE?t=735))
- Seashell is passive and counts plant evolutions nearby (Nocturne 2023-02-23, [J8k9B2TfTxE 00:13:18](https://youtu.be/J8k9B2TfTxE?t=798))
- More evolutions give more Rank (Nocturne 2023-02-23, [J8k9B2TfTxE 00:13:18](https://youtu.be/J8k9B2TfTxE?t=798))
- Vials are doubled by the Laboratory bonus (Nocturne 2023-02-23, [J8k9B2TfTxE 00:15:53](https://youtu.be/J8k9B2TfTxE?t=953))
- Claiming AFK gains gives a chance of extra Gaming progress (Nocturne 2023-02-23, [J8k9B2TfTxE 00:19:04](https://youtu.be/J8k9B2TfTxE?t=1144))
- Kitsune Roxie maximizes time gained from AFK progress (Nocturne 2023-02-23, [J8k9B2TfTxE 00:19:36](https://youtu.be/J8k9B2TfTxE?t=1176))
- The Gaming skill is unlocked in World 5 and has only a few mechanics. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:00:00](https://youtu.be/J8k9B2TfTxE?t=0))
- Two Sailing artifacts benefit Gaming. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:23](https://youtu.be/J8k9B2TfTxE?t=983))
- Gummy Orb from Candied Island gives more Gaming Bits depending on Slab progress. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:55](https://youtu.be/J8k9B2TfTxE?t=1015))
- Weather Book from Cloudy Quay gives more Bits based on Gaming level. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:55](https://youtu.be/J8k9B2TfTxE?t=1015))
- Early game let each newly unlocked plant grow to maximum level at least once for the Logbook multiplier. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:01:36](https://youtu.be/J8k9B2TfTxE?t=96))
- First Fertilizer priority is garden capacity so more plants can be grown each check. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:02:13](https://youtu.be/J8k9B2TfTxE?t=133))
- Second priority is base value of plants; spend more here than on Growth Cycle. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:02:47](https://youtu.be/J8k9B2TfTxE?t=167))
- Unlock mutations as soon as possible since each is better than the base Leaf plant. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:03:51](https://youtu.be/J8k9B2TfTxE?t=231))
- Spend DNA Splices from harvesting plants to get a percentage chance to unlock the next mutation. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:03:51](https://youtu.be/J8k9B2TfTxE?t=231))
- Elegant Seashell is one of the best unlocks; he would spend a couple days to get it ASAP. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:08:00](https://youtu.be/J8k9B2TfTxE?t=480))
- The earlier Seashell is unlocked the more evolutions and multiplier you get. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:08:00](https://youtu.be/J8k9B2TfTxE?t=480))
- Purrmep Statue is the one Divinity statue that benefits Gaming. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:55](https://youtu.be/J8k9B2TfTxE?t=1015))
- Seashell grows quickly and gives huge gains (Nocturne 2023-02-23, [J8k9B2TfTxE 00:13:48](https://youtu.be/J8k9B2TfTxE?t=828))
- Giant Tomato gives 5% more Gaming EXP per plate level. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:23](https://youtu.be/J8k9B2TfTxE?t=983))
- Saucy Sausage gives 6% more Bits per plate level in the Dinner menu. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:23](https://youtu.be/J8k9B2TfTxE?t=983))
- Head Chef Bread gives roughly 4% more Bits per plate level. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:23](https://youtu.be/J8k9B2TfTxE?t=983))
- There are currently no Gaming bonuses in World 3. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:16:23](https://youtu.be/J8k9B2TfTxE?t=983))
- Fertilizer tab has 3 options available as soon as Gaming is unlocked. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:02:13](https://youtu.be/J8k9B2TfTxE?t=133))
- Fungi takes only about 10-20 splices to unlock. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:04:22](https://youtu.be/J8k9B2TfTxE?t=262))
- Sprinkler is unlocked very early and instantly grows Sprouts but needs time to recharge. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:06:25](https://youtu.be/J8k9B2TfTxE?t=385))
- GameJoy Stamp in World 1 increases Gaming EXP. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:14:18](https://youtu.be/J8k9B2TfTxE?t=858))
- There are no Statues for Gaming. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:14:50](https://youtu.be/J8k9B2TfTxE?t=890))
- Bit by Bit gives more Gaming Pixels per bubble level. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:15:23](https://youtu.be/J8k9B2TfTxE?t=923))
- Dust Mote vial needs a Catching item and gives 3% Gaming EXP per level. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:15:23](https://youtu.be/J8k9B2TfTxE?t=923))
- Oozie Soul vial gives 1% more Bits per level. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:15:23](https://youtu.be/J8k9B2TfTxE?t=923))
- Post Office Gaming Loot Crate makes 9% of AFK gains count toward Gaming; it needs many boxes. (Nocturne 2023-02-23, [J8k9B2TfTxE 00:15:53](https://youtu.be/J8k9B2TfTxE?t=953))
- Boaty Bubble gives flat Sailing Speed at a good rate but costs many Gaming Pixels. (Nocturne 2023-02-17, [hcx5Dkb751E 00:24:01](https://youtu.be/hcx5Dkb751E?t=1441))
- Kitsune is a later upgrade making plants grow in about 20 to 30 minutes. (Griffy 2023-01-07, [bebWu_FrTEE 00:01:31](https://youtu.be/bebWu_FrTEE?t=91))
- The new skills slightly remind him of idle skilling and spelunking. (Griffy 2023-01-07, [bebWu_FrTEE 00:01:31](https://youtu.be/bebWu_FrTEE?t=91))
- Get the sprinkler and shovel ASAP in gaming because they help hugely. (Griffy 2023-01-07, [bebWu_FrTEE 00:01:31](https://youtu.be/bebWu_FrTEE?t=91))
<!-- CLAIMS:END -->
