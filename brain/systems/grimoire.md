---
name: grimoire
guide_written: 2026-12-22
description: Grimoire: state, how it works, links, plan, today
---
# Grimoire

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autiszemo
- Toolbox: class-specific/grimoire (guide L194)
- AutoReview: The Grimoire
- Planner: model/grimoire.py
- Creator rows: 68
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: blocker   # masterclass duty (Zemo + Topher)
goal: "Total Grimoire upgrades 3,043 -> 3,150 to unlock Talents for Me, not for Thee; damage + accuracy first (Griffy)"
coverage: sourced
ladder:
  - {tier: 1, target: "3,150 total upgrades (unlocks Talents for Me, not for Thee, 40.2K type-2 bones)", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Damage + accuracy so AFK Info hits the target map", source: "Griffy", date: "2026-10-16"}
  - {tier: 3, target: "4,100 then 4,600 total; Ribbon Winning 32 -> 50, Grey Tome Book 50 -> 90", source: "AutoReview", date: "2026-11-28"}
now_path: "grimoire.totalUpgradeLevels"
objective: {rung: 1, now: "3,043", target: "3,150", eta_days: null}
check: {cadence: daily, who: "Autiszemo", helpers: ["Autistopher"]   # Zack 2026-11-28: Zemo owns, Topher bench only if a hard push needs him
, look_at: "total upgrades, bones 309M/290M/291M/1.58B"}
buffs: []
triggers:
  - {when: "Grimoire not a top-10 need", then: "Death Bringers move to Spelunking (CLAUDE.md masterclass rule)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy every affordable level now (about 11 first levels: 6 on bone type 0, 3 on type 1, 2 on type 2), then farm bones toward 3,150 (107 levels)", stat: "total upgrades", gain_pct: null, unblocks: [], source: "AutoReview + Griffy 2026-10-16 yxgmoZQ59mY 00:46:35", active_min: 10, wait_hr: null, cost: null, urgent: true}
  - {kind: routine, do: "Charred Bones at peak gravestone count, just before expiry", stat: "bones", gain_pct: null, unblocks: [], source: "Griffy 2026-10-16 yxgmoZQ59mY 00:52:00", active_min: 5, wait_hr: null, cost: null, urgent: false}
# Filled 2026-11-28: bones 309M/290M/291M/1.58B by type 0-3; type 3 has no open upgrade. 107 levels is not affordable today, it's a bone grind
# GAP: per-level cost growth + locked unlock conditions not in parser
```
<!-- GOAL:END -->

<!-- STAGES:START -->
```yaml
# T247 queue 96 stages block. Stage tag per row = my read (creators named no AutoReview stage); rows from the approved GOAL ladder above + KB section 28
# Ladder totals 3,150 / 4,100 / 4,600 are long passed (7,136 total on 20261220T1548); Grey Tome Book 90 (AutoReview 11-28) still open at 81
stages:
  - {stage: "Early W6", label: "Account-wide skulls", note: "Total levels unlock the all-character skulls: Experience 1,475, Damage 3,750, Talent 4,600 (max 30), Droprate 5,600", source: "KB 28 (Toolbox game data)", date: "2026-11-13",
     drivers: [{name: "Total Grimoire levels", data: "account.grimoire.totalUpgradeLevels"}, {name: "Skull of Major Talent level", data: "account.grimoire.upgrades.39.level", target: 30}]}
  - {stage: "Mid W6", label: "Damage + accuracy", note: "Damage and accuracy first so AFK Info hits the target map", source: "Griffy", date: "2026-10-16",
     drivers: [{name: "Wraith Damage level", data: "account.grimoire.upgrades.0.level"}, {name: "Wraith Accuracy level", data: "account.grimoire.upgrades.1.level"}, {name: "Skull of Major Damage level", data: "account.grimoire.upgrades.35.level"}]}
  - {stage: "Late W6", label: "Grey Tome Book + next unlock", note: "Grey Tome Book 50 -> 90; buy cheap levels anywhere to reach the next unlock sooner (bones are the bottleneck)", source: "AutoReview 2026-11-28; Discord 2025-03-08 (older)", date: "2026-11-28",
     drivers: [{name: "Grey Tome Book level", data: "account.grimoire.upgrades.17.level", target: 90}, {name: "Next unlock at total levels", data: "account.grimoire.nextUnlock.unlockLevel"}]}
```
<!-- STAGES:END -->

## How it works
- Hoarding upgrades pay per power of 10 HELD, so spending has a cost. The spend plans keep 10% of any pile with a Hoarding upgrade on it (Zack asked for this Dec 22, 10% is my read; batch3_review.KEEP). Talents that say 'ever collected' (Wraith Overlord, Dustwalker, Tachyon Truth) don't drop when you spend.
- Unlocks count total levels. Wraith Defence V opened at 7,100 and starts almost free, so it's the cheapest way to 7,200.
- All the Wraith Destruction upgrades add together, so +8% base per level on number IV beats another level on I to III.
- Discounted buys: Daily Shopping Spree makes the first 32 masterclass buys a day 80% cheaper (32 at his talent level). One pool for armory, Grimoire, Compass and Tesseract (Toolbox getMasterclassDiscountsLeft, game option 480). While any are left the save shows the discounted price, so a walk past them must use 5x. It goes to [[royal_armory]] first.
- Bones come from Death Bringer AFK hours as Charred Bones (Zack), all to Zemo.

## What matters at each stage
- Here now: 7,136 levels, past Will309's 5,600 (ZbaPEpGKh7I). Spend what's there, no parked character.
- Next: Death of the Atom Price at 7,500 makes every atom cheaper.
- Maximize AFK gains before using Charred Bones (Griffy N5yJ4-tZLbY 00:51:37).

## What to skip
- The three Ripped Page upgrades at 7,600+ do nothing yet (their text says the pages are missing).

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Plan
- Live decision: `brain/review.yaml` (Grimoire).

## Today (written by the decision layer each pull)

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (66, newest first)
### 2026
- Grimoire only at 3300; skull a major drop rate so push Grimoire to 5600 for DR. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Push Grimoire to 5,600 upgrades for the drop rate skull. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Reach the previously discussed thousand target to start accumulating bones for Death Bringer progress; the target's exact name is unstated here. (Griffy 2026-11-07, [__0_dvPFI_E 00:12:21](https://youtu.be/__0_dvPFI_E?t=741))
- Upgrade damage and accuracy; AFK Info displays accuracy, which must be sufficient to hit the target. (Griffy 2026-10-16, [yxgmoZQ59mY 00:46:35](https://youtu.be/yxgmoZQ59mY?t=2795))
- Build gravestone count to its peak, then use Charred Bones just before expiry to receive an hour at peak efficiency. (Griffy 2026-10-16, [yxgmoZQ59mY 00:52:00](https://youtu.be/yxgmoZQ59mY?t=3120))
- Farm a thousand fragments to unlock the bone supply; he estimates two or three days here and roughly a week across classes. (Griffy 2026-10-16, [yxgmoZQ59mY 00:52:59](https://youtu.be/yxgmoZQ59mY?t=3179))
- A map without placement notes on the chart can simply run on auto; specified portal placement targets peak bone rates. (Griffy 2026-10-16, [yxgmoZQ59mY 00:53:26](https://youtu.be/yxgmoZQ59mY?t=3206))
- Bored Beans require 300 health; compare displayed bone counts to choose the best farming source. (Griffy 2026-10-16, [yxgmoZQ59mY 00:53:58](https://youtu.be/yxgmoZQ59mY?t=3238))
- Level Graveyard further to eliminate the current gap and reach full uptime. (Griffy 2026-10-16, [yxgmoZQ59mY 00:54:38](https://youtu.be/yxgmoZQ59mY?t=3278))
- Push Rift until its next AFK requirement, then switch to Death Bringer farming. (Griffy 2026-10-16, [yxgmoZQ59mY 01:10:59](https://youtu.be/yxgmoZQ59mY?t=4259))
- Death Bringer progression requires active play, including using accumulated bone consumables; leaving auto running is allowed but offline AFK is not. (Griffy 2026-10-16, [yxgmoZQ59mY 00:47:25](https://youtu.be/yxgmoZQ59mY?t=2845))
- Reaching frogs' two-accuracy requirement is insufficient when seventeen damage is too low against their 129 health. (Griffy 2026-10-16, [yxgmoZQ59mY 00:48:16](https://youtu.be/yxgmoZQ59mY?t=2896))
- Farm Green Mushrooms, then Bored Beans, then Walking Sticks, using Nuttos for the next bone tier. (Griffy 2026-10-16, [yxgmoZQ59mY 00:50:43](https://youtu.be/yxgmoZQ59mY?t=3043))
- Actively attacking Bored Beans raises his displayed bone estimate from roughly 18,000 to 108,000. (Griffy 2026-10-16, [yxgmoZQ59mY 00:54:13](https://youtu.be/yxgmoZQ59mY?t=3253))
- Stay at Bored Beans while Walking Sticks require 4,500 and the next shown option requires 10,000. (Griffy 2026-10-16, [yxgmoZQ59mY 00:54:47](https://youtu.be/yxgmoZQ59mY?t=3287))
- Wraith mode has separate progression: farm bones and spend them on Grimoire upgrades. (Griffy 2026-10-16, [yxgmoZQ59mY 00:44:52](https://youtu.be/yxgmoZQ59mY?t=2692))
- Monster cards show bone counts instead of kills; different enemies drop different quantities and later bone tiers such as ribcages. (Griffy 2026-10-16, [yxgmoZQ59mY 00:46:13](https://youtu.be/yxgmoZQ59mY?t=2773))
- Purchasing more upgrades unlocks further Grimoire options, like the Vault. (Griffy 2026-10-16, [yxgmoZQ59mY 00:48:09](https://youtu.be/yxgmoZQ59mY?t=2889))
- He references a community chart by Critical Error, updated by Wheelchair, identifying efficient bone-farming maps. (Griffy 2026-10-16, [yxgmoZQ59mY 00:48:39](https://youtu.be/yxgmoZQ59mY?t=2919))
- He plans to skip most World 2 farming, using Walking Sticks and Nuttos at bottom portals before World 3. (Griffy 2026-10-16, [yxgmoZQ59mY 00:51:07](https://youtu.be/yxgmoZQ59mY?t=3067))
- Ribbon Shelf unlocks a mechanic supplying multipliers to individual meals. (Griffy 2026-10-16, [yxgmoZQ59mY 00:51:27](https://youtu.be/yxgmoZQ59mY?t=3087))
- AFK Info estimates active hourly bones; a one-hour Charred Bone awards that displayed quantity. (Griffy 2026-10-16, [yxgmoZQ59mY 00:51:44](https://youtu.be/yxgmoZQ59mY?t=3104))
- Compact platforms where enemies stay together can build several hundred graveyard count. (Griffy 2026-10-16, [yxgmoZQ59mY 00:53:41](https://youtu.be/yxgmoZQ59mY?t=3221))
- He says a one-hour bone can award more than an actual hour of active farming because it uses peak accumulated efficiency. (Griffy 2026-10-16, [yxgmoZQ59mY 00:52:00](https://youtu.be/yxgmoZQ59mY?t=3120))
- Maximize AFK gains before spending accumulated bones for large resource payouts. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:51:37](https://youtu.be/N5yJ4-tZLbY?t=3097))
- Unlock AFK bone accumulation early even before serious Wraith progression; it is accessible from the first mob. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:52:07](https://youtu.be/N5yJ4-tZLbY?t=3127))
- Wear fishing gear in Wraith mode to maximize fishing efficiency and thereby crit chance and damage. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:48:33](https://youtu.be/N5yJ4-tZLbY?t=2913))
- Without collected bones he spends remaining points on base strength instead of Wraith Overlord. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:53:39](https://youtu.be/N5yJ4-tZLbY?t=3219))
- Add Wraith Form and Grimoire to the bar when using that mode. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:56:14](https://youtu.be/N5yJ4-tZLbY?t=3374))
- Farm one thousand ember or burned bones to unlock bone gains from normal combat AFK claims. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:51:06](https://youtu.be/N5yJ4-tZLbY?t=3066))
- Wraith Form toggles a separate progression mode that drastically reduces normal stats. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:45:27](https://youtu.be/N5yJ4-tZLbY?t=2727))
- Leveling Wraith Form increases wraith damage; that mode requires its own wraith damage progression. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:45:58](https://youtu.be/N5yJ4-tZLbY?t=2758))
- The Grimoire talent opens upgrades and passively boosts bones. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:45:58](https://youtu.be/N5yJ4-tZLbY?t=2758))
- Bones are the currency used for Grimoire upgrades. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:46:30](https://youtu.be/N5yJ4-tZLbY?t=2790))
- Graveyard Shift boosts bones found but bones can only be earned in Wraith mode. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:47:02](https://youtu.be/N5yJ4-tZLbY?t=2822))
- Marauder Style grants wraith damage and accuracy per hundred Grimoire upgrades. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:48:03](https://youtu.be/N5yJ4-tZLbY?t=2883))
- Bulwark Style provides wraith defense and HP. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:48:03](https://youtu.be/N5yJ4-tZLbY?t=2883))
- Famine of Fish grants wraith crit chance and damage per power of ten fishing efficiency. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:48:03](https://youtu.be/N5yJ4-tZLbY?t=2883))
- Ribbon Winning gives all characters a daily chance at an extra ribbon. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:49:03](https://youtu.be/N5yJ4-tZLbY?t=2943))
- Ribbons are unlocked through Wraith mode. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:49:03](https://youtu.be/N5yJ4-tZLbY?t=2943))
- Wraith Overlord gives multiplicative account-wide damage per power of ten lifetime wraith bones. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:50:35](https://youtu.be/N5yJ4-tZLbY?t=3035))
- A twenty-four-hour normal combat AFK claim grants twenty-four bones after the unlock. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:51:06](https://youtu.be/N5yJ4-tZLbY?t=3066))
- Each consumable bone grants one hour of the selected mob's bone resource based on AFK information. (Griffy 2026-10-04, [N5yJ4-tZLbY 00:51:37](https://youtu.be/N5yJ4-tZLbY?t=3097))
- Unlock Deathbringer to access ribbons for further account bonuses. (Griffy 2026-09-21, [KHuU392EW-4 00:36:44](https://youtu.be/KHuU392EW-4?t=2204))
- Deathbringer bone bonuses are useful for its masterclass resource. (Griffy 2026-09-21, [KHuU392EW-4 00:44:32](https://youtu.be/KHuU392EW-4?t=2672))
- Grimoire is a straight flat boost of bones; fantastic (Pulse 2026-09-20, [DWEVaYI4iWA 00:20:59](https://youtu.be/DWEVaYI4iWA?t=1259))
- Extra talent points from the grimoire translate into Royal Guardian so max or push this out. (Pulse 2026-09-13, [hM-HC11gshI 00:08:44](https://youtu.be/hM-HC11gshI?t=524))
- This merit week make sure bones are up and dropping all resources. (Pulse 2026-09-13, [hM-HC11gshI 00:08:14](https://youtu.be/hM-HC11gshI?t=494))
- Crop scientist will be the end goal of the DB grimoire for this progression. (Pulse 2026-09-13, [hM-HC11gshI 00:08:44](https://youtu.be/hM-HC11gshI?t=524))
- Reviewee has 4000 bones in inventory; push to 150 easily then see where to go. (Pulse 2026-09-13, [hM-HC11gshI 00:09:17](https://youtu.be/hM-HC11gshI?t=557))
- Max out the great book bonus from tome; easily in range and a big source of bones and masterclass resources. (Pulse 2026-09-13, [hM-HC11gshI 00:09:48](https://youtu.be/hM-HC11gshI?t=588))
- Put a little bit into crop evil but it does not hurt since medals are such a pain; grimoire is in a good place. (Pulse 2026-09-13, [hM-HC11gshI 00:10:18](https://youtu.be/hM-HC11gshI?t=618))
- Crop scientist matters for drop rate and scales exponentially with further metal crops; grimoire is one of the few sources to buff it. (Pulse 2026-09-13, [hM-HC11gshI 00:09:17](https://youtu.be/hM-HC11gshI?t=557))
- Death Bringer can provide talent points to other master classes, including Royal Guardian. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:16:15](https://youtu.be/IbKDBxBJRzQ?t=975))
- Prioritize Death Bringer's talent-point source because Death Bringer is easy to farm early. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:16:25](https://youtu.be/IbKDBxBJRzQ?t=985))
- Yummy Peach Ring should be among the first ribbons raised to rank 20. (Griffy 2026-08-03, [ypb7kpQov30 00:08:07](https://youtu.be/ypb7kpQov30?t=487))
- Wraith form is strong and one of the easiest class forms to max. (Griffy 2026-08-03, [ypb7kpQov30 00:08:07](https://youtu.be/ypb7kpQov30?t=487))
- Two Deathbringers can potentially farm twice as much bone progression resource. (Griffy 2026-08-03, [ypb7kpQov30 00:14:44](https://youtu.be/ypb7kpQov30?t=884))
- Ribbons are especially valuable for increasing meal bonuses. (Griffy 2026-08-03, [ypb7kpQov30 00:08:07](https://youtu.be/ypb7kpQov30?t=487))
- A bone functions like masterclass time candy and provides an hour of the currently farmed bone resource. (Griffy 2026-08-03, [ypb7kpQov30 00:14:44](https://youtu.be/ypb7kpQov30?t=884))
- Wraith progression provides talent levels and ribbon bonuses plus stronger Tome bonuses. (Griffy 2026-08-03, [ypb7kpQov30 00:08:07](https://youtu.be/ypb7kpQov30?t=487))
- Wraith transformation bone and ribcage progression requires active play rather than ordinary AFK. (Griffy 2026-07-29, [_maMoJLg6YE 02:57:19](https://youtu.be/_maMoJLg6YE?t=10639))
- Bin Goosey gives daily ribbons the stated chances of extra tiers: fifty-five percent plus one and forty-five plus three and ten plus five. (Griffy 2026-07-19, [8C9vFwK6bUg 00:38:56](https://youtu.be/8C9vFwK6bUg?t=2336))
- Unlock ribbons through Death Bringer. (Griffy 2026-01-29, [dliS5ZjijlA 01:06:03](https://youtu.be/dliS5ZjijlA?t=3963))
### 2025
- Super Grimoire for bone gains when using Wraith Form. (Griffy 2025-11-28, [fo2WwEKsty0 00:24:31](https://youtu.be/fo2WwEKsty0?t=1471))
- Upgrade Vault is like the Death Bringer grimoire but upgraded with money instead of bones. (Griffy 2025-02-04, [k7JuP6nt0JA 00:00:00](https://youtu.be/k7JuP6nt0JA?t=0))
<!-- CLAIMS:END -->
