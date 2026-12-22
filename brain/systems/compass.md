---
name: compass
guide_written: 2026-12-22
description: Compass: state, how it works, links, plan, today
---
# Compass

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistacular
- Toolbox: class-specific/compass (guide L195)
- AutoReview: Compass
- Planner: model/compass.py
- Creator rows: 125
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: blocker   # masterclass duty, #3 account need
goal: "Dust gains first, then damage + accuracy to reach Walking Sticks (Griffy 2026-11-07)"
coverage: sourced
ladder:
  - {tier: 1, target: "Dust-gain upgrades before progressing (Elemental path 15/24)", source: "Griffy", date: "2026-11-07"}
  - {tier: 2, target: "Damage + accuracy to reach Walking Sticks; defer the 62K-cost upgrade", source: "Griffy", date: "2026-11-07"}
  - {tier: 3, target: "Moons -> another Exalted Stamp buy for the Crystalline Stamp", source: "Griffy", date: "2026-11-07"}
objective: {rung: 1, now: "Elemental 15/24, Medallion Drops 67, Ring Drops II 70", target: "Elemental 20", eta_days: null}
check: {cadence: daily, who: "Autistacular", look_at: "dust balances vs cheapest dust upgrade, medallions found"}
buffs:
  - {source: "Medallion Drops 67, Medallion Magnate 3, The Luck Factor 4/25", world: 7, owned: true, now: null, next: null, owner: "Autistacular"}
triggers:
  - {when: "Compass needed", then: "Tacular AFKs for Aethermoons (Zack 2026-11-27)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Short daytime Tempest session: spend dust on dust-gain first, then Tempest damage/accuracy", stat: "dust", gain_pct: null, unblocks: [], source: "Griffy 2026-11-07 __0_dvPFI_E 37:01", active_min: 15, wait_hr: null, cost: null, urgent: false}
# GAP: dust type per upgrade + locked unlock conditions not in parser
```
<!-- GOAL:END -->

<!-- STAGES:START -->
```yaml
# T245 queue 96 stages block. Stage tag per row = my read (Griffy named no AutoReview stage); rows from the approved GOAL ladder above
stages:
  - {stage: "Mid W6", label: "Dust first", note: "Buy dust-gain upgrades before pushing further (Elemental path to 24)", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Compass levels bought", data: "account.compass.totalUpgradeLevels"}, {name: "Dust collected all time", data: "account.compass.totalDustsCollected"}]}
  - {stage: "Late W6", label: "Damage + accuracy", note: "Push damage and accuracy to reach Walking Sticks; hold the 62K-cost upgrade", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Abominations killed", data: "account.compass.totalKilledAbominations"}, {name: "Medallions found", data: "account.compass.totalAcquiredMedallions"}]}
  - {stage: "Early W7", label: "Moons -> Exalted Stamp", note: "Moons feed another Exalted Stamp buy for the Crystalline Stamp", source: "Griffy", date: "2026-11-07",
     drivers: [{name: "Exalted Stamps used", data: "account.compass.usedExaltedStamps"}, {name: "Exalted Stamps left", data: "account.compass.remainingExaltedStamps"}]}
```
<!-- STAGES:END -->


## How it works
- Hoarding upgrades pay per power of 10 HELD, so spending has a cost. The spend plans keep 10% of any pile with a Hoarding upgrade on it (Zack asked for this Dec 22, 10% is my read; batch3_review.KEEP). Talents that say 'ever collected' (Wraith Overlord, Dustwalker, Tachyon Truth) don't drop when you spend.
- Path upgrades open the next tile in that path. A tile's place in the path = the path level it needs (Toolbox groupedUpgrades). The optimizer never sees locked tiles.
- Discounted buys: Daily Shopping Spree makes the first 32 masterclass buys a day 80% cheaper (32 at his talent level). One pool for armory, Grimoire, Compass and Tesseract (Toolbox getMasterclassDiscountsLeft, game option 480). While any are left the save shows the discounted price, so a walk past them must use 5x. It goes to [[royal_armory]] first.
- Exalted Stamps: each level costs about 20x the last, so the 9th is affordable only with the discount. The 10th is out of reach.

## What matters at each stage
- Here now: Exalted Stamps are the end goal for Wind Walker (Pulse hM-HC11gshI 00:10:48). Crystallin, Mason Jar, Card, Multitool, Golden Sixes and three skill stamps are done. Next: Maxo Slappo (Pulse 6sAjlzBW2sk 00:24:28) or Violence (p_sdoTnpX6c).
- Then dust gains (Griffy __0_dvPFI_E 00:37:01), then damage.
- Nomadic path is for bonuses outside Tempest (Griffy C2oiRVIpmq8 00:26:46), but its next tiles cost hundreds of billions each.

## What to skip
- Exalting Base Damage or Critical stamps (Pulse p_sdoTnpX6c). Aluminium Atom until Cooldust is in the trillions.

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Plan
- Live decision: `brain/review.yaml` (Compass).

## Today (written by the decision layer each pull)

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (122, newest first)
### 2026
- Compass only at 4700 levels with many unlocks missing; invest more time into Windwalker. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Active Wind Walkers benefit from farming more Nova dust during masterclass income week. (Pulse 2026-11-13, [0DX3KPt_VlM 00:03:42](https://youtu.be/0DX3KPt_VlM?t=222))
- Use moons to obtain another Exalted Stamp purchase for the Crystalline Stamp. (Griffy 2026-11-07, [__0_dvPFI_E 00:31:50](https://youtu.be/__0_dvPFI_E?t=1910))
- Press R again after each arrow to reset auto-attack while attack-speed development is incomplete. (Griffy 2026-11-07, [__0_dvPFI_E 00:37:52](https://youtu.be/__0_dvPFI_E?t=2272))
- Stand beside the boss on the side without monster spawns so auto mode casts skills without running toward other enemies. (Griffy 2026-11-07, [__0_dvPFI_E 00:38:21](https://youtu.be/__0_dvPFI_E?t=2301))
- Alternatively, leave the character auto-attacking the boss without casting abilities. (Griffy 2026-11-07, [__0_dvPFI_E 00:38:36](https://youtu.be/__0_dvPFI_E?t=2316))
- If positioning cannot keep auto mode focused on the boss, disable auto and leave the character attacking overnight. (Griffy 2026-11-07, [__0_dvPFI_E 00:43:09](https://youtu.be/__0_dvPFI_E?t=2589))
- Seek additional damage because damage is difficult to obtain in Wind Walker form. (Griffy 2026-11-07, [__0_dvPFI_E 00:44:38](https://youtu.be/__0_dvPFI_E?t=2678))
- A small master-class investment in jade multipliers and discounts helps advance the Jade Emporium. (Griffy 2026-11-07, [__0_dvPFI_E 00:39:24](https://youtu.be/__0_dvPFI_E?t=2364))
- An ice bow makes the current boss fight faster. (Griffy 2026-11-07, [__0_dvPFI_E 00:37:41](https://youtu.be/__0_dvPFI_E?t=2261))
- Farm bows of every elemental type in World 1 or World 2, then consider dust rings once unlocked. (Griffy 2026-11-07, [__0_dvPFI_E 00:40:01](https://youtu.be/__0_dvPFI_E?t=2401))
- Hunt deer to increase overall dust. (Griffy 2026-11-07, [__0_dvPFI_E 00:32:45](https://youtu.be/__0_dvPFI_E?t=1965))
- Goblins are unattractive because elevation and scattered deer spawns require excessive movement. (Griffy 2026-11-07, [__0_dvPFI_E 00:35:49](https://youtu.be/__0_dvPFI_E?t=2149))
- The current area gives only one dust per kill, making its dust returns poor. (Griffy 2026-11-07, [__0_dvPFI_E 00:38:45](https://youtu.be/__0_dvPFI_E?t=2325))
- Let the farming setup ramp before using moons or their potential reward is wasted. (Griffy 2026-11-07, [__0_dvPFI_E 00:39:48](https://youtu.be/__0_dvPFI_E?t=2388))
- Rings are unavailable until World 4; prepare bows meanwhile to help push bosses. (Griffy 2026-11-07, [__0_dvPFI_E 00:40:19](https://youtu.be/__0_dvPFI_E?t=2419))
- The rat-map boss has 229 million health and is beyond his current ability. (Griffy 2026-11-07, [__0_dvPFI_E 00:41:12](https://youtu.be/__0_dvPFI_E?t=2472))
- Giga Frogs are much better than Walking Sticks for this setup; he had confused the choice with Death Bringer farming. (Griffy 2026-11-07, [__0_dvPFI_E 00:35:57](https://youtu.be/__0_dvPFI_E?t=2157))
- Giga Frogs provide only slightly lower returns than the tested World 2 maps with much lower requirements. (Griffy 2026-11-07, [__0_dvPFI_E 00:43:31](https://youtu.be/__0_dvPFI_E?t=2611))
- Farming suitable bows is the remaining obstacle to moving into World 2. (Griffy 2026-11-07, [__0_dvPFI_E 00:36:15](https://youtu.be/__0_dvPFI_E?t=2175))
- At Wind Walker's release, boss fights required prolonged babysitting and could run overnight for fourteen hours. (Griffy 2026-11-07, [__0_dvPFI_E 00:38:02](https://youtu.be/__0_dvPFI_E?t=2282))
- He wants the ninja-stealth upgrade to keep pushing Sneaking. (Griffy 2026-11-07, [__0_dvPFI_E 00:44:17](https://youtu.be/__0_dvPFI_E?t=2657))
- A moon immediately awards substantial dust based on the current setup; he illustrates a 165,000 reward. (Griffy 2026-11-07, [__0_dvPFI_E 00:32:31](https://youtu.be/__0_dvPFI_E?t=1951))
- He defers the 62,000-cost upgrade and increases damage and accuracy to reach Walking Sticks. (Griffy 2026-11-07, [__0_dvPFI_E 00:33:08](https://youtu.be/__0_dvPFI_E?t=1988))
- The defeated abomination grants base defense. (Griffy 2026-11-07, [__0_dvPFI_E 00:36:37](https://youtu.be/__0_dvPFI_E?t=2197))
- He wants substantial investment in dust gains before progressing further. (Griffy 2026-11-07, [__0_dvPFI_E 00:37:01](https://youtu.be/__0_dvPFI_E?t=2221))
- The next boss reward provides Tempest critical chance. (Griffy 2026-11-07, [__0_dvPFI_E 00:38:54](https://youtu.be/__0_dvPFI_E?t=2334))
- Upgrade stones have differing success chances; a Compass upgrade guarantees success when using five hundred. (Griffy 2026-11-07, [__0_dvPFI_E 00:40:27](https://youtu.be/__0_dvPFI_E?t=2427))
- He initially says Nuttos, then corrects the other abomination location to the tower-defense map. (Griffy 2026-11-07, [__0_dvPFI_E 00:41:27](https://youtu.be/__0_dvPFI_E?t=2487))
- Defeating this abomination awards Tempest damage. (Griffy 2026-11-07, [__0_dvPFI_E 00:41:54](https://youtu.be/__0_dvPFI_E?t=2514))
- Additional abomination kills gradually help class experience for every character. (Griffy 2026-11-07, [__0_dvPFI_E 00:42:12](https://youtu.be/__0_dvPFI_E?t=2532))
- The defeated abomination provides Wind Walker talent points. (Griffy 2026-11-07, [__0_dvPFI_E 00:43:50](https://youtu.be/__0_dvPFI_E?t=2630))
- He initially considers Walking Sticks, then favors Bored Beans because his accuracy is below the Walking Sticks requirement. (Griffy 2026-11-07, [__0_dvPFI_E 00:32:05](https://youtu.be/__0_dvPFI_E?t=1925))
- He tentatively routes Walking Sticks, Sandcastles, then Mafiosos; World 3 monster health is still too high. (Griffy 2026-11-07, [__0_dvPFI_E 00:34:08](https://youtu.be/__0_dvPFI_E?t=2048))
- He finds Carrotmen a good farming spot after testing alternatives. (Griffy 2026-11-07, [__0_dvPFI_E 00:35:20](https://youtu.be/__0_dvPFI_E?t=2120))
- He does not know the best map and recommends experimentation, considering Wood Boards? as an alternative. (Griffy 2026-11-07, [__0_dvPFI_E 00:35:03](https://youtu.be/__0_dvPFI_E?t=2103))
- World 2 introduces the next dust type, called night dust in the captions. (Griffy 2026-11-07, [__0_dvPFI_E 00:37:45](https://youtu.be/__0_dvPFI_E?t=2265))
- He sees no worthwhile moon purchase when current upgrades are too expensive. (Griffy 2026-11-07, [__0_dvPFI_E 00:39:01](https://youtu.be/__0_dvPFI_E?t=2341))
- He avoids overusing moons for an atom-related unlock that the account cannot yet use. (Griffy 2026-11-07, [__0_dvPFI_E 00:36:48](https://youtu.be/__0_dvPFI_E?t=2208))
- He questions the fight's value because entry cost three hundred thousand, despite defeating another abomination. (Griffy 2026-11-07, [__0_dvPFI_E 00:42:03](https://youtu.be/__0_dvPFI_E?t=2523))
- He believes bow weapon-power ranges improve with the world being farmed, rather than the individual monster. (Griffy 2026-11-07, [__0_dvPFI_E 00:37:13](https://youtu.be/__0_dvPFI_E?t=2233))
- Farm one thousand fragments at Green Mushrooms to unlock Wind Walker's AFK moons. (Griffy 2026-10-28, [C2oiRVIpmq8 00:16:45](https://youtu.be/C2oiRVIpmq8?t=1005))
- Develop Wind Walker before spending the available million on Sneaking upgrades. (Griffy 2026-10-28, [C2oiRVIpmq8 00:17:27](https://youtu.be/C2oiRVIpmq8?t=1047))
- Defeat the initial abomination when first entering Wind Walker form. (Griffy 2026-10-28, [C2oiRVIpmq8 00:24:38](https://youtu.be/C2oiRVIpmq8?t=1478))
- Invest in nomadic bonuses when seeking external benefits rather than further Tempest pushing. (Griffy 2026-10-28, [C2oiRVIpmq8 00:26:46](https://youtu.be/C2oiRVIpmq8?t=1606))
- Level an existing Compass upgrade to open additional neighboring tiles; his example opens two. (Griffy 2026-10-28, [C2oiRVIpmq8 00:26:57](https://youtu.be/C2oiRVIpmq8?t=1617))
- Buy damage, accuracy, and multishot upgrades up to the shown thousand-cost range to prepare for the next map. (Griffy 2026-10-28, [C2oiRVIpmq8 00:35:47](https://youtu.be/C2oiRVIpmq8?t=2147))
- Buy the corresponding cost reduction when an upgrade becomes expensive. (Griffy 2026-10-28, [C2oiRVIpmq8 00:37:37](https://youtu.be/C2oiRVIpmq8?t=2257))
- A small item indicator identifies Tempest weapons. (Griffy 2026-10-28, [C2oiRVIpmq8 00:38:38](https://youtu.be/C2oiRVIpmq8?t=2318))
- AFK information displays hourly dust gains, similar to Death Bringer's resource display. (Griffy 2026-10-28, [C2oiRVIpmq8 00:40:42](https://youtu.be/C2oiRVIpmq8?t=2442))
- Monster cards show Tempest health, accuracy requirements, and dust rewards. (Griffy 2026-10-28, [C2oiRVIpmq8 00:42:13](https://youtu.be/C2oiRVIpmq8?t=2533))
- Check a monster's possible drops, farm a fire bow there, then use it against fire-weak abominations if needed. (Griffy 2026-10-28, [C2oiRVIpmq8 00:43:02](https://youtu.be/C2oiRVIpmq8?t=2582))
- Reach World 4 and its strong damage rings; ring unlocks are central to overcoming World 2 and World 3 stalls. (Griffy 2026-10-28, [C2oiRVIpmq8 00:43:52](https://youtu.be/C2oiRVIpmq8?t=2632))
- Green Mushrooms can drop an ice bow. (Griffy 2026-10-28, [C2oiRVIpmq8 00:45:01](https://youtu.be/C2oiRVIpmq8?t=2701))
- Delay medallion farming until more talent points improve speed, then revisit earlier worlds for their damage benefits. (Griffy 2026-10-28, [C2oiRVIpmq8 00:45:19](https://youtu.be/C2oiRVIpmq8?t=2719))
- Additional abominations remain at Giga Frogs and the Baba Yaga map; the Giga Frog boss has fifty-two-thousand health. (Griffy 2026-10-28, [C2oiRVIpmq8 00:45:48](https://youtu.be/C2oiRVIpmq8?t=2748))
- Save Wind Walker's AFK consumables during ordinary play, then consume them for dust upgrades instead of extended active farming. (Griffy 2026-10-28, [C2oiRVIpmq8 00:46:45](https://youtu.be/C2oiRVIpmq8?t=2805))
- For ordinary monsters, use a dust bow, a dust ring, and an elemental ring matching the monster's weakness. (Griffy 2026-10-28, [C2oiRVIpmq8 00:39:13](https://youtu.be/C2oiRVIpmq8?t=2353))
- For abominations, use an elemental bow and damage rings, or dust rings if damage is sufficient. (Griffy 2026-10-28, [C2oiRVIpmq8 00:39:40](https://youtu.be/C2oiRVIpmq8?t=2380))
- Defeat two abominations to unlock the World 2 door. (Griffy 2026-10-28, [C2oiRVIpmq8 00:40:13](https://youtu.be/C2oiRVIpmq8?t=2413))
- Medallion collection eventually becomes necessary when Wind Walker reaches a hard progression stop. (Griffy 2026-10-28, [C2oiRVIpmq8 00:35:03](https://youtu.be/C2oiRVIpmq8?t=2103))
- Although two abominations unlock World 2, he wants more damage before tackling its five-thousand-health monsters. (Griffy 2026-10-28, [C2oiRVIpmq8 00:43:25](https://youtu.be/C2oiRVIpmq8?t=2605))
- Insufficient damage makes his current World 2 dust rates mediocre. (Griffy 2026-10-28, [C2oiRVIpmq8 00:45:09](https://youtu.be/C2oiRVIpmq8?t=2709))
- An ice bow can outperform the dust bow against ice-weak monsters through additional elemental damage despite losing the dust bonus. (Griffy 2026-10-28, [C2oiRVIpmq8 00:44:38](https://youtu.be/C2oiRVIpmq8?t=2678))
- At release, unsuccessful upgrades ruined thousands of bows and consumed hours before guaranteed upgrades were available. (Griffy 2026-10-28, [C2oiRVIpmq8 00:34:07](https://youtu.be/C2oiRVIpmq8?t=2047))
- Consume the thousand fragments to unlock Aether moons from AFK claims; he believes only combat claims qualify. (Griffy 2026-10-28, [C2oiRVIpmq8 00:17:03](https://youtu.be/C2oiRVIpmq8?t=1023))
- He obtained enough fragments for the AFK mechanic in roughly a day or an overnight session. (Griffy 2026-10-28, [C2oiRVIpmq8 00:17:15](https://youtu.be/C2oiRVIpmq8?t=1035))
- The apparently intertwined Compass upgrade tree has five paths. (Griffy 2026-10-28, [C2oiRVIpmq8 00:24:55](https://youtu.be/C2oiRVIpmq8?t=1495))
- The elemental path unlocks major features such as elemental bows and rings. (Griffy 2026-10-28, [C2oiRVIpmq8 00:25:16](https://youtu.be/C2oiRVIpmq8?t=1516))
- The wolf path supplies combat stats such as accuracy, attack, attack speed, and multishot. (Griffy 2026-10-28, [C2oiRVIpmq8 00:25:47](https://youtu.be/C2oiRVIpmq8?t=1547))
- Defeating an abomination unlocks its upgrade; the first Green Mushroom abomination provides base Tempest damage. (Griffy 2026-10-28, [C2oiRVIpmq8 00:26:02](https://youtu.be/C2oiRVIpmq8?t=1562))
- The nomadic path supplies benefits outside Tempest, including Sneaking, talents, printing, damage, exalted stamps, and atoms. (Griffy 2026-10-28, [C2oiRVIpmq8 00:26:24](https://youtu.be/C2oiRVIpmq8?t=1584))
- Compass upgrades can supply a multiplicative jade-gain bonus; his example reaches twice jade gain. (Griffy 2026-10-28, [C2oiRVIpmq8 00:27:10](https://youtu.be/C2oiRVIpmq8?t=1630))
- Moon of Sneak increases ninja-twin stealth but requires the next dust type. (Griffy 2026-10-28, [C2oiRVIpmq8 00:32:04](https://youtu.be/C2oiRVIpmq8?t=1924))
- Elemental Vision reveals abomination weaknesses in AFK information. (Griffy 2026-10-28, [C2oiRVIpmq8 00:33:28](https://youtu.be/C2oiRVIpmq8?t=2008))
- Matching an abomination's elemental weakness substantially increases damage. (Griffy 2026-10-28, [C2oiRVIpmq8 00:33:37](https://youtu.be/C2oiRVIpmq8?t=2017))
- Stone Drops unlocks upgrade stones for Tempest bows and rings. (Griffy 2026-10-28, [C2oiRVIpmq8 00:33:47](https://youtu.be/C2oiRVIpmq8?t=2027))
- Later improvements can make medallion collection cheaper and less rare. (Griffy 2026-10-28, [C2oiRVIpmq8 00:35:29](https://youtu.be/C2oiRVIpmq8?t=2129))
- His initial hundred-thousand dust reserve came from farming Green Mushrooms for Aethermites, not a default starting amount. (Griffy 2026-10-28, [C2oiRVIpmq8 00:36:00](https://youtu.be/C2oiRVIpmq8?t=2160))
- The survival path includes health, defense, movement speed, and extra dust collection. (Griffy 2026-10-28, [C2oiRVIpmq8 00:36:24](https://youtu.be/C2oiRVIpmq8?t=2184))
- Moon Dust Hoarding grants Tempest defense per power of ten Moon Dust and provides no benefit before obtaining Moon Dust. (Griffy 2026-10-28, [C2oiRVIpmq8 00:36:38](https://youtu.be/C2oiRVIpmq8?t=2198))
- Even small health and defense purchases contribute toward additional damage per hundred Compass upgrades. (Griffy 2026-10-28, [C2oiRVIpmq8 00:36:47](https://youtu.be/C2oiRVIpmq8?t=2207))
- Tempest weapons roll randomized stats such as speed and weapon power; he is unsure whether reach also rolls. (Griffy 2026-10-28, [C2oiRVIpmq8 00:38:45](https://youtu.be/C2oiRVIpmq8?t=2325))
- Dust bows always have extra dust percentage, while Blizzard bows always have ice-element damage. (Griffy 2026-10-28, [C2oiRVIpmq8 00:38:56](https://youtu.be/C2oiRVIpmq8?t=2336))
- Bean of Eternal Boredom is weak to fire. (Griffy 2026-10-28, [C2oiRVIpmq8 00:41:07](https://youtu.be/C2oiRVIpmq8?t=2467))
- Each defeated abomination opens a new upgradeable stat. (Griffy 2026-10-28, [C2oiRVIpmq8 00:41:21](https://youtu.be/C2oiRVIpmq8?t=2481))
- He concludes Wind Walker should reach World 2 quickly for dust, unlike Death Bringer's tendency to skip it. (Griffy 2026-10-28, [C2oiRVIpmq8 00:41:52](https://youtu.be/C2oiRVIpmq8?t=2512))
- He expects saved AFK hours to accelerate later progress once higher talent points are available. (Griffy 2026-10-28, [C2oiRVIpmq8 00:42:43](https://youtu.be/C2oiRVIpmq8?t=2563))
- He wants a few exalted stamps and Sneaking upgrades but avoids extensive pushing because Wind Walker occupies the active slot. (Griffy 2026-10-28, [C2oiRVIpmq8 00:46:09](https://youtu.be/C2oiRVIpmq8?t=2769))
- He believes entering a party dungeon removes Tempest form and recommends avoiding it during the run. (Griffy 2026-10-28, [C2oiRVIpmq8 00:40:59](https://youtu.be/C2oiRVIpmq8?t=2459))
- He initially believes Bored Beans is the appropriate farming location for the current resource while deferring expensive upgrades. (Griffy 2026-10-28, [C2oiRVIpmq8 00:41:33](https://youtu.be/C2oiRVIpmq8?t=2493))
- Bows and rings supply elemental effects and dust bonuses for Tempest progression. (Griffy 2026-10-28, [C2oiRVIpmq8 00:25:29](https://youtu.be/C2oiRVIpmq8?t=1529))
- Grumblus Guarantee? makes a Tempest stone succeed when applying a stack of five hundred. (Griffy 2026-10-28, [C2oiRVIpmq8 00:34:01](https://youtu.be/C2oiRVIpmq8?t=2041))
- Medallion Collection allows each monster to drop its Commando? medallion only in Tempest form at a one-in-five-thousand chance. (Griffy 2026-10-28, [C2oiRVIpmq8 00:34:20](https://youtu.be/C2oiRVIpmq8?t=2060))
- He defers the upgrade that improves all Tempest weapon drop chances. (Griffy 2026-10-28, [C2oiRVIpmq8 00:35:37](https://youtu.be/C2oiRVIpmq8?t=2137))
- Compass upgrades improve base critters and Trapper Vision or Eagle Eye effectiveness through Trapper Drone. (Griffy 2026-10-28, [C2oiRVIpmq8 00:37:08](https://youtu.be/C2oiRVIpmq8?t=2228))
- New portals require their specified dust payment; he cites fifty dust and then a displayed 189-dust portal. (Griffy 2026-10-28, [C2oiRVIpmq8 00:40:27](https://youtu.be/C2oiRVIpmq8?t=2427))
- You can now hold down to upgrade super quickly in Wind Walker's Compass (Pulse 2026-10-16, [NEQ-qRLEfC4 00:04:06](https://youtu.be/NEQ-qRLEfC4?t=246))
- Farm all medallions to strengthen bonuses including Tempest damage and improve progression. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:08:00](https://youtu.be/N5yJ4-tZLbY?t=4080))
- Eventually defeat all abominations for additional class XP as regular leveling slows. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:11:07](https://youtu.be/N5yJ4-tZLbY?t=4267))
- Farm and upgrade bows and rings; carry several equipment sets to swap for different elemental targets. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:04:56](https://youtu.be/N5yJ4-tZLbY?t=3896))
- Advancing to later Tempest worlds requires defeating enough abominations and sometimes clearing every abomination. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:10:37](https://youtu.be/N5yJ4-tZLbY?t=4237))
- Tempest Form toggles the alternate mode; investing more points increases Tempest damage. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:04:25](https://youtu.be/N5yJ4-tZLbY?t=3865))
- Tempest mobs take different elemental damage types requiring appropriately rolled bows. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:04:56](https://youtu.be/N5yJ4-tZLbY?t=3896))
- Compass is the interactable upgrade interface analogous to Grimoire. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:05:27](https://youtu.be/N5yJ4-tZLbY?t=3927))
- The Compass talent boosts dust which is Wind Walker's equivalent of Deathbringer bones. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:05:58](https://youtu.be/N5yJ4-tZLbY?t=3958))
- Eternal Hunt summons a reindeer whose death helps respawns and temporarily increases dust found per reindeer kill. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:06:28](https://youtu.be/N5yJ4-tZLbY?t=3988))
- Elemental Mayhem grants Tempest elemental damage and multishot chance; elemental damage is better than raw damage in this form. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:07:30](https://youtu.be/N5yJ4-tZLbY?t=4050))
- The medallion talent opens the collection and unlocked medallions can drop in Tempest Form. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:08:00](https://youtu.be/N5yJ4-tZLbY?t=4080))
- A later bonus greatly increases drop chance for a limited number of kills after daily reset. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:08:32](https://youtu.be/N5yJ4-tZLbY?t=4112))
- Medallions can only be farmed in Tempest mode. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:09:03](https://youtu.be/N5yJ4-tZLbY?t=4143))
- Each abomination killed adds one times class XP for all characters. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:10:05](https://youtu.be/N5yJ4-tZLbY?t=4205))
- Abominations are boss versions of mob types within Tempest Form. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:10:37](https://youtu.be/N5yJ4-tZLbY?t=4237))
- The displayed Tempest defense talent grants accuracy per hundred Compass upgrade levels and matters only in Tempest Form. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:07:30](https://youtu.be/N5yJ4-tZLbY?t=4050))
- Pumpin Power grants Tempest critical chance per twenty-five breedability levels. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:07:30](https://youtu.be/N5yJ4-tZLbY?t=4050))
- Shiny Medallions gives all characters the displayed class-XP multiplier for mobs whose medallions are owned. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:08:00](https://youtu.be/N5yJ4-tZLbY?t=4080))
- Dust Walker grants account-wide mob coin bonuses per power of ten dust collected. (Griffy 2026-10-04, [N5yJ4-tZLbY 01:10:05](https://youtu.be/N5yJ4-tZLbY?t=4205))
- Extra elemental damage and multi-shoot chance good; slightly weaker but still yes; compass gives a lot itself (Pulse 2026-09-20, [DWEVaYI4iWA 00:45:33](https://youtu.be/DWEVaYI4iWA?t=2733))
- Circle-shaped compass bonuses can be bought with Nova Dust and give 1.17x higher bonuses. (Pulse 2026-09-12, [3VlaPX_gLkA 00:02:35](https://youtu.be/3VlaPX_gLkA?t=155))
- Wind Walker also provides extra Royal Guardian talent points. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:16:30](https://youtu.be/IbKDBxBJRzQ?t=990))
- Only Wind Walker can enter Wind Walker form. (Griffy 2026-08-03, [ypb7kpQov30 00:03:03](https://youtu.be/ypb7kpQov30?t=183))
### 2025
- Super Compass for dust gains only in Tempest Form. (Griffy 2025-11-28, [fo2WwEKsty0 00:13:15](https://youtu.be/fo2WwEKsty0?t=795))
<!-- CLAIMS:END -->
