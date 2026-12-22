---
name: menagerie
guide_written: 2026-12-22
description: Menagerie: state, how it works, links, plan, today
---
# Menagerie

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/menagerie (guide L174)
- AutoReview: Luminous Menagerie
- Planner: model/menagerie.py
- Creator rows: 290
- Findings: none
- Open gaps: 17: How to get Shells (3 for rank 4) | 18: Pink Jellyfish unlock: what it takes | 19: Path to Sneaking Mastery 2 (Menagerie mission) | 39: Breezy Battle (10) + Citric Conflict (28): one-time proper push plan; worship 500+ needed for Equinox + Menagerie
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Rank up the Menagerie (rank 6) to open its gates: plate cap +10, Breeding Crucible, Shiny OverLVs, Night Marina odds, Cooking T13"
coverage: partial   # audit 2026-11-28: r1-r2 Pulse 2026-11-12 6sAjlzBW2sk; r3 already Pulse
ladder:
  - {tier: 1, target: "Rank 6 -> 7 (needs 3 shells, have 0)", source: "Toolbox", date: "2026-11-27"}
  - {tier: 2, target: "Mission 6: Worship best waves 961 -> 1100", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Buy next Black Star (owned 2)", source: "Pulse", date: "2026-11-16"}
now_path: "menagerie.shells"
objective: {rung: 1, now: 0, target: 3, eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "lumi (6.49K, +241), shells, missions"}
buffs:
  - {source: "Black Stars (doubler)", world: 7, owned: true, now: 2, next: 3, owner: "Autisticles"}
triggers:
  - {when: "shell gained", then: "check rank-up"}
  - {when: "Black Star affordable", then: "buy it (Pulse: strongest, scales hard, 1-2 more)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy cheapest boost (#4, Lv 6, 1.25K lumi) with the 6.49K on hand", stat: "boost", gain_pct: null, unblocks: [], source: "my_read", active_min: 1, wait_hr: null, cost: 1250, urgent: false}
  - {kind: unlock, do: "Push Worship waves 961 -> 1100 for Mission 6", stat: "mission", gain_pct: null, unblocks: ["shells"], source: "Toolbox", active_min: 20, wait_hr: null, cost: null, urgent: false}
# feeds Cooking speed (account priority) via Cooking T13. Mission 6 depends on Worship (Bish drives it, Tacular runs totem waves).
# audit 2026-11-28: r1 Rank 6 -> 7 shells: Pulse 2026-11-12 6sAjlzBW2sk 00:15:52 (Pink Jellyfish gives 7 shells, push coins).
# audit 2026-11-28: r2 Worship best waves 1100: Pulse 2026-11-12 6sAjlzBW2sk 00:17:56 (good time for TD best waves now given low roast buff). 1100 target = game data.
```
<!-- GOAL:END -->

## How it works
- Rank needs shells, shells come from missions. Rank 10 opens cheaper summoning upgrades.

## What matters at each stage
- Keep missions and Lumi per hour about level (Pulse 6sAjlzBW2sk 00:12:18). One or two Black Stars early, they scale hard (glvAam8Mol8 00:09:23).
- Dump Lumi in the shiny boost before a shiny week, once rank 22 opens it (Pulse NfjrxaFR91w).

## What to skip
- Waiting on time-gated missions. Most of the remaining ones are (Pulse glvAam8Mol8 00:07:57).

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
# T254 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: Menagerie rank 9, shells 0 of 4 needed for the next rank; Best Waves mission 1,211 of 1,300 (claims 4); Black Stars 3 owned, 1 left; lumi 40.5K at 648/hr
# r1: Pink Jellyfish gives 7 shells, push coins (Pulse 2026-11-12); r2: good time for TD best waves now (Pulse 2026-11-12), 1100 = game data; r3: Black Star strongest, scales hard, 1-2 more (Pulse)
# FLAGS for spec review (ladder not changed): r1 passed (rank 9 vs 7); r2 passed (best waves 1,211 vs 1,100; mission now asks 1,300); r3 passed (3 Black Stars vs owned 2); objective stale (rank 6 -> 7, 3 shells)
stages:
  - {stage: "Early W7", label: "Rank 6 -> 7 (needs 3 shells)", note: "Ladder r1", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Menagerie rank", data: "account.menagerie.rank", target: 7}, {name: "Shells", data: "account.menagerie.shells"}, {name: "Shells needed for next rank", data: "account.menagerie.shellReq"}]}
  - {stage: "Mid W7", label: "Mission 6: Worship best waves 961 -> 1100", note: "Ladder r2; Bish drives Worship, Tacular runs totem waves", source: "Toolbox", date: "2026-11-27",
     drivers: [{name: "Best Waves mission progress", data: "account.menagerie.missions.5.progress", target: 1100}, {name: "Best Waves mission requirement", data: "account.menagerie.missions.5.requirement"}]}
  - {stage: "Late W7", label: "Buy next Black Star", note: "Ladder r3 (owned 2 then)", source: "Pulse", date: "2026-11-16",
     drivers: [{name: "Black Stars owned", data: "account.menagerie.doublers.blackStars.owned", target: 3}, {name: "Black Stars left", data: "account.menagerie.doublers.blackStars.left"}, {name: "Lumi", data: "account.menagerie.lumi"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (264, newest first)
### 2026
- 25 cosmic balls okay; 10 Omega balls very hard to get and give 6x bonus to arcade. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- First in trifecta of Lumi income packs, needed for deep menagerie progress: 2x Lumi per hour, 3 missions, 5 research points; $10; S tier. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- $20: 3x Lumi per hour, doublers, 10 Omega balls, ogre pet plus version +35% marble and parchment drop rate for Royal Guardian; parchment becomes true drop rate. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Magni pet 25x sailing loot, 5x artifact find; plus version 100x sailing loot, 400x captain XP, 20x artifact find. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Menagerie is weak as a new mechanic and offers room to gain. (Will309 2026-12-19, [L5kisKdeeIE 0:0](https://youtu.be/L5kisKdeeIE?t=0))
- Includes research shape, brings Lumi per hour from 6x to 18x, palette black stars for prisma and exalt multi, plus one for line showcase; easy S tier, $35. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Fixed Silver Jellyfish from Luminous Menagerie not fully multiplying all obol bonuses. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- The new mission wants 10 Celestial Skulls for the first shell, then 15 more each. (Pulse 2026-12-17, [Y_TWIBKezKM 0:0](https://youtu.be/Y_TWIBKezKM?t=0))
- One new mission added to Luminous Menagerie. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Shiny week with Luminous Menagerie buffs let them hit anvil green stack and glimbo green stacks and a vial for the shiny frog. (Pulse 2026-12-06, [1x8mPyvI3RA 0:0](https://youtu.be/1x8mPyvI3RA?t=0))
- Endgamers still push vials via shiny; vial bonuses are very powerful deep into world seven. (Pulse 2026-12-06, [1x8mPyvI3RA 0:0](https://youtu.be/1x8mPyvI3RA?t=0))
- For active late game farms he recommends luminous menagerie pushing. (Pulse 2026-12-02, [6qHdCZ4XcKE 0:0](https://youtu.be/6qHdCZ4XcKE?t=0))
- In dead weeks push Menagerie, parchment and marble at Flombeiges, W7 cards and Dragon statue. (Pulse 2026-12-02, [6qHdCZ4XcKE 0:0](https://youtu.be/6qHdCZ4XcKE?t=0))
- Luminous menagerie rank 36 bonus makes Bubba's first upgrade cheaper; only 32 people have it unlocked. (Pulse 2026-12-01, [t4nuKk6NlcQ 0:0](https://youtu.be/t4nuKk6NlcQ?t=0))
- Player at rank 19 lacks Night Mariner; push Luminous menagerie to get Mariners as it is a big artifact find boost. (Pulse 2026-11-28, [ZHhQx8EYBQ4 0:0](https://youtu.be/ZHhQx8EYBQ4?t=0))
- Luminous menagerie upgrade that stops over-stim resetting is owned so no excuse; even without it getting daily amber in matters more. (Pulse 2026-11-28, [MJnPHGUgues 0:0](https://youtu.be/MJnPHGUgues?t=0))
- Pretty much every shiny critter has some use even if only for green stacking. (Pulse 2026-11-25, [P5GrP_nwnqA 0:0](https://youtu.be/P5GrP_nwnqA?t=0))
- Tortoise critter gives tomb (tome) points so keep it in mind. (Pulse 2026-11-25, [P5GrP_nwnqA 0:0](https://youtu.be/P5GrP_nwnqA?t=0))
- Cooking speed scales linearly and is more relevant than ever because of luminous menagerie. He will take it today. (Pulse 2026-11-21, [a48-3ATg1GI 0:0](https://youtu.be/a48-3ATg1GI?t=0))
- Dump Lumi into the Menagerie shiny boost before a shiny week. (Pulse 2026-11-20, [NfjrxaFR91w 0:0](https://youtu.be/NfjrxaFR91w?t=0))
- Luminous Menagerie progression recently boosted shiny critter income; speaker gets 15x from it; the boost is low on the right-hand boosts side and hard for many to reach. (Pulse 2026-11-20, [NfjrxaFR91w 0:0](https://youtu.be/NfjrxaFR91w?t=0))
- Lumi gains vial bonus is nice. (Pulse 2026-11-20, [NfjrxaFR91w 0:0](https://youtu.be/NfjrxaFR91w?t=0))
- Spelunking vial upgrades include efficiency and extra coral which is needed more now for luminous menagerie. (Pulse 2026-11-20, [NfjrxaFR91w 0:0](https://youtu.be/NfjrxaFR91w?t=0))
- Push from Sneaking mastery seven to eight for the mission. (Pulse 2026-11-16, [glvAam8Mol8 00:00:52](https://youtu.be/glvAam8Mol8?t=52))
- Buy the accessible additional Black Star; he considers Black Stars particularly strong. (Pulse 2026-11-16, [glvAam8Mol8 00:08:24](https://youtu.be/glvAam8Mol8?t=504))
- Catch up lagging cavern layers to reach the nearby shell reward. (Pulse 2026-11-16, [glvAam8Mol8 00:13:54](https://youtu.be/glvAam8Mol8?t=834))
- The depth mission supplies shell opportunities at each five-hundred-depth increment. (Pulse 2026-11-16, [glvAam8Mol8 00:03:03](https://youtu.be/glvAam8Mol8?t=183))
- The reviewed upload is two weeks old, so apparently locked missions may already be unlocked. (Pulse 2026-11-16, [glvAam8Mol8 00:07:32](https://youtu.be/glvAam8Mol8?t=452))
- Passing one hundred stickers earns another shell. (Pulse 2026-11-16, [glvAam8Mol8 00:17:57](https://youtu.be/glvAam8Mol8?t=1077))
- Reaching twenty thousand account levels will probably be annoying. (Pulse 2026-11-16, [glvAam8Mol8 00:00:49](https://youtu.be/glvAam8Mol8?t=49))
- Most remaining missions are time-gated. (Pulse 2026-11-16, [glvAam8Mol8 00:07:57](https://youtu.be/glvAam8Mol8?t=477))
- Pink Jellyfish progression is gated by coins. (Pulse 2026-11-16, [glvAam8Mol8 00:09:52](https://youtu.be/glvAam8Mol8?t=592))
- Black Stars are cheap initially but scale aggressively in cost; consider one or two. (Pulse 2026-11-16, [glvAam8Mol8 00:09:23](https://youtu.be/glvAam8Mol8?t=563))
- He tentatively suggests one more point in the shown boost once affordable, but its name is not spoken. (Pulse 2026-11-16, [glvAam8Mol8 00:08:14](https://youtu.be/glvAam8Mol8?t=494))
- He says packs are the main way to massively increase Lumi, producing roughly an eighteen-times difference. (Pulse 2026-11-16, [glvAam8Mol8 00:10:05](https://youtu.be/glvAam8Mol8?t=605))
- The Menagerie upgrade prevents losing overstim; without it, a failed run can waste weeks or months of accumulated value. (Pulse 2026-11-14, [hHCR-YblfcM 00:10:09](https://youtu.be/hHCR-YblfcM?t=609))
- Keep missions and extra lumi per hour approximately the same; now a good time to put points into lumi. (Pulse 2026-11-12, [6sAjlzBW2sk 00:12:18](https://youtu.be/6sAjlzBW2sk?t=738))
- Strongly recommends picking up a black star or two for the gaming palette; first eight doubler placements are figured out. (Pulse 2026-11-12, [6sAjlzBW2sk 00:12:18](https://youtu.be/6sAjlzBW2sk?t=738))
- Prisma and exalt doublers are SSS tier no-brainers; account has both done. (Pulse 2026-11-12, [6sAjlzBW2sk 00:12:49](https://youtu.be/6sAjlzBW2sk?t=769))
- Construction build rate doubler is really relevant for meta and very strong. (Pulse 2026-11-12, [6sAjlzBW2sk 00:12:49](https://youtu.be/6sAjlzBW2sk?t=769))
- Artifact find chance doubler is crazy strong a true multi; two black stars can 4x or more find chance and final artifacts are hard to get. (Pulse 2026-11-12, [6sAjlzBW2sk 00:13:20](https://youtu.be/6sAjlzBW2sk?t=800))
- Ballot multiplier doubler is also really solid; same tier as construction and artifact find chance by personal preference. (Pulse 2026-11-12, [6sAjlzBW2sk 00:13:20](https://youtu.be/6sAjlzBW2sk?t=800))
- Pow doubler is a very strong multiplier but a luxury purchase once more black stars; the other three should be gotten now. (Pulse 2026-11-12, [6sAjlzBW2sk 00:13:51](https://youtu.be/6sAjlzBW2sk?t=831))
- Definitely push shrines and construction boost; free real estate though scales aggressively. (Pulse 2026-11-12, [6sAjlzBW2sk 00:14:21](https://youtu.be/6sAjlzBW2sk?t=861))
- Jelly operator boost is really strong. (Pulse 2026-11-12, [6sAjlzBW2sk 00:14:52](https://youtu.be/6sAjlzBW2sk?t=892))
- Sneaking mastery 8 is pretty easy nowadays; try pushing it. (Pulse 2026-11-12, [6sAjlzBW2sk 00:17:23](https://youtu.be/6sAjlzBW2sk?t=1043))
- Pushing hole depths gives more opals to reach 500; only 13 away and doable in a day or two. (Pulse 2026-11-12, [6sAjlzBW2sk 00:18:57](https://youtu.be/6sAjlzBW2sk?t=1137))
- Next big unlock is boost to legend talents which is significant; first strike doubles for wizard is just okay; max flare level is good. (Pulse 2026-11-12, [6sAjlzBW2sk 00:11:47](https://youtu.be/6sAjlzBW2sk?t=707))
- Research boost is a good place and could be pushed to about a million. (Pulse 2026-11-12, [6sAjlzBW2sk 00:14:21](https://youtu.be/6sAjlzBW2sk?t=861))
- Shiny critters boost worth a few purchases at about 1 million cost since you can do 20-minute claims after divinity week. (Pulse 2026-11-12, [6sAjlzBW2sk 00:14:52](https://youtu.be/6sAjlzBW2sk?t=892))
- All summoning gains boost: get to about 2 million cost; slow races only when focusing on it. (Pulse 2026-11-12, [6sAjlzBW2sk 00:14:52](https://youtu.be/6sAjlzBW2sk?t=892))
- Account already has upgrades it wants; boosting lumi power makes everything easier. (Pulse 2026-11-12, [6sAjlzBW2sk 00:15:22](https://youtu.be/6sAjlzBW2sk?t=922))
- Pink jellyfish gives seven shells; get coins as far as possible; if final currency not reached account needs coin work. (Pulse 2026-11-12, [6sAjlzBW2sk 00:15:52](https://youtu.be/6sAjlzBW2sk?t=952))
- Red jellyfish: hit all break points for a chance at each; push to about 2 million; seems overinvested on six; first four cabins need love; push third cav. (Pulse 2026-11-12, [6sAjlzBW2sk 00:16:22](https://youtu.be/6sAjlzBW2sk?t=982))
- Getting 40k hours on Fractal Island gives a monumental buff that helped him push mastery 8 to 9 and is plus one shell. (Pulse 2026-11-12, [6sAjlzBW2sk 00:17:23](https://youtu.be/6sAjlzBW2sk?t=1043))
- Turtle depths including manic is pretty easy and account is close; consider doing it now. (Pulse 2026-11-12, [6sAjlzBW2sk 00:17:23](https://youtu.be/6sAjlzBW2sk?t=1043))
- Endless summoning is low; reaching 300 takes about 10 minutes and push toward 350 for 1-3 shells. (Pulse 2026-11-12, [6sAjlzBW2sk 00:17:56](https://youtu.be/6sAjlzBW2sk?t=1076))
- Best waves tower defense: he hates TD but now is a good time given low roast buff. (Pulse 2026-11-12, [6sAjlzBW2sk 00:17:56](https://youtu.be/6sAjlzBW2sk?t=1076))
- Divinity week is coming tomorrow so a fantastic time to get god rank 25; turkey meal will be annoying. (Pulse 2026-11-12, [6sAjlzBW2sk 00:18:27](https://youtu.be/6sAjlzBW2sk?t=1107))
- Worker class is easy: get to 10 super easily; 11 and 12 may be a bit harder. (Pulse 2026-11-12, [6sAjlzBW2sk 00:18:27](https://youtu.be/6sAjlzBW2sk?t=1107))
- Total artifacts will come but are annoying; slabs are down and 1800 unique items should be within reach. (Pulse 2026-11-12, [6sAjlzBW2sk 00:20:27](https://youtu.be/6sAjlzBW2sk?t=1227))
- Work on green stacks for copper sample digits; account is close with probably easy ones missing. (Pulse 2026-11-12, [6sAjlzBW2sk 00:20:57](https://youtu.be/6sAjlzBW2sk?t=1257))
- Empress showdowns only apply in statue week; doing cavern layers doubles up on menagerie shells and may take half an hour to an hour. (Pulse 2026-11-12, [6sAjlzBW2sk 00:20:57](https://youtu.be/6sAjlzBW2sk?t=1257))
- Gaming bits seems low for this account; work on it. (Pulse 2026-11-12, [6sAjlzBW2sk 00:21:28](https://youtu.be/6sAjlzBW2sk?t=1288))
- Five chromatic no flash would put you at about 16 which allows Bubba resets every 24-48 hours; another plus one. (Pulse 2026-11-12, [6sAjlzBW2sk 00:21:28](https://youtu.be/6sAjlzBW2sk?t=1288))
- Glunko can reach about a million kills with enough damage and bone jingles in a day or two possibly three or four. (Pulse 2026-11-12, [6sAjlzBW2sk 00:22:28](https://youtu.be/6sAjlzBW2sk?t=1348))
- Yellow jellyfish personal preference: construction exp around 2x then everything else and lumi gains feels near optimal. (Pulse 2026-11-12, [6sAjlzBW2sk 00:16:52](https://youtu.be/6sAjlzBW2sk?t=1012))
- AFK all characters on map for neon coral for a day for shiny pets; same with charcoal and purple salt; free shells. (Pulse 2026-11-12, [6sAjlzBW2sk 00:19:27](https://youtu.be/6sAjlzBW2sk?t=1167))
- Death Note mini bosses: put Death Bringer on Glunko map as it forces respawn about every 15-20 minutes. (Pulse 2026-11-12, [6sAjlzBW2sk 00:21:58](https://youtu.be/6sAjlzBW2sk?t=1318))
- Forge speed boost seems useless to him. (Pulse 2026-11-12, [6sAjlzBW2sk 00:14:52](https://youtu.be/6sAjlzBW2sk?t=892))
- Orion first upgrade and poppy first upgrade are ass; max level for atoms is very expensive one at a time; land rank is okay but later. (Pulse 2026-11-12, [6sAjlzBW2sk 00:15:22](https://youtu.be/6sAjlzBW2sk?t=922))
- Luminous menagerie is the new endgamer's mechanic. (Pulse 2026-11-12, [6sAjlzBW2sk 00:11:17](https://youtu.be/6sAjlzBW2sk?t=677))
- Beast Master now is one of the better times to farm shiny critters due to luminagerie (Pulse 2026-11-09, [HBSm_S8tUEY 00:02:36](https://youtu.be/HBSm_S8tUEY?t=156))
- Use active Wind Walker to push shinies in Lumina's menagerie; pump each type to 24-25 then move on; aim later for 27-30. (Pulse 2026-10-31, [6JgdYbiEKus 00:23:23](https://youtu.be/6JgdYbiEKus?t=1403))
- V-man enhancement: 50% chance to reduce incubator time by 3 seconds applies to shinies too; millions of days gained. (Pulse 2026-10-31, [6JgdYbiEKus 00:24:24](https://youtu.be/6JgdYbiEKus?t=1464))
- Good active options with luminous menagerie: clan works and statues and active wind walker and parchment farming. (Pulse 2026-10-28, [PWk2JH4H7MU 00:07:42](https://youtu.be/PWk2JH4H7MU?t=462))
- Good AFK options: divinity even off week and dragon statues and page farming and EXP farming. (Pulse 2026-10-28, [PWk2JH4H7MU 00:07:42](https://youtu.be/PWk2JH4H7MU?t=462))
- Equinox becomes even more relevant with menagerie. (Pulse 2026-10-28, [PWk2JH4H7MU 00:00:31](https://youtu.be/PWk2JH4H7MU?t=31))
- Extra Menagerie missions boost scales aggressively; 19 levels at roughly 6-7 hours per level; critical for progressing missions. (Pulse 2026-10-21, [WBhBkFer4bc 00:00:30](https://youtu.be/WBhBkFer4bc?t=30))
- Keep missions boost and second shelf second upgrade roughly level with slight priority on the second shelf. (Pulse 2026-10-21, [WBhBkFer4bc 00:01:01](https://youtu.be/WBhBkFer4bc?t=61))
- Never neglect extra Lumi boost; stay on it to pump Lumi gains since it unlocks everything else; near necessity for free-to-play. (Pulse 2026-10-21, [WBhBkFer4bc 00:01:01](https://youtu.be/WBhBkFer4bc?t=61))
- Recommends pushing deeper into research because the Lumi multiplier scales harder than expected. (Pulse 2026-10-21, [WBhBkFer4bc 00:03:05](https://youtu.be/WBhBkFer4bc?t=185))
- Cooking speed boost is highly worth your time. (Pulse 2026-10-21, [WBhBkFer4bc 00:03:35](https://youtu.be/WBhBkFer4bc?t=215))
- Pick and choose mechanic-specific boosts; put a few points in each to get rolling then focus on the ones you want to push. (Pulse 2026-10-21, [WBhBkFer4bc 00:07:13](https://youtu.be/WBhBkFer4bc?t=433))
- See the rest of the boosts on Idleon Toolbox; he avoids spoiling himself. (Pulse 2026-10-21, [WBhBkFer4bc 00:12:50](https://youtu.be/WBhBkFer4bc?t=770))
- Minehead mighty farmer (income) doubler should be your first; huge extra income. (Pulse 2026-10-21, [WBhBkFer4bc 00:13:21](https://youtu.be/WBhBkFer4bc?t=801))
- Base damage two is a shoe-in second because it scales harder than base damage one. (Pulse 2026-10-21, [WBhBkFer4bc 00:13:52](https://youtu.be/WBhBkFer4bc?t=832))
- Daily transfusion should be number one even though he hasn't done it yet. (Pulse 2026-10-21, [WBhBkFer4bc 00:18:28](https://youtu.be/WBhBkFer4bc?t=1108))
- Cell mutation is a huge damage buff not replaceable by other doublers; he ranks it first or second. (Pulse 2026-10-21, [WBhBkFer4bc 00:19:29](https://youtu.be/WBhBkFer4bc?t=1169))
- Plump database should be top five. (Pulse 2026-10-21, [WBhBkFer4bc 00:22:03](https://youtu.be/WBhBkFer4bc?t=1323))
- Science-terrific gives extra bonuses from crop scientists and is amazing. (Pulse 2026-10-21, [WBhBkFer4bc 00:22:37](https://youtu.be/WBhBkFer4bc?t=1357))
- Sap surge and gravel pound are strong; he'd put sap sixth and gravel seventh. (Pulse 2026-10-21, [WBhBkFer4bc 00:22:37](https://youtu.be/WBhBkFer4bc?t=1357))
- Wholesale pricing is straight cost reduction and agreed good. (Pulse 2026-10-21, [WBhBkFer4bc 00:24:40](https://youtu.be/WBhBkFer4bc?t=1480))
- Bottomless shakers doubles chance of extra free usage; maybe number one with wholesale pricing second. (Pulse 2026-10-21, [WBhBkFer4bc 00:24:40](https://youtu.be/WBhBkFer4bc?t=1480))
- Late sushi revolves around sushi EXP; do third degree searing first then second degree searing. (Pulse 2026-10-21, [WBhBkFer4bc 00:25:12](https://youtu.be/WBhBkFer4bc?t=1512))
- Both shakers are best for time-gated sushi; buy and never look back as the meta revolves around the three shakers. (Pulse 2026-10-21, [WBhBkFer4bc 00:26:15](https://youtu.be/WBhBkFer4bc?t=1575))
- Gaming planet: Prisma bubble bonus for Violet and honey yellow for higher exalt stamp bonus; put two in each; do this and never look back. (Pulse 2026-10-21, [WBhBkFer4bc 00:27:16](https://youtu.be/WBhBkFer4bc?t=1636))
- Build rate is a massive multiplier needed for jellyfish and shrines; go for it third. (Pulse 2026-10-21, [WBhBkFer4bc 00:27:16](https://youtu.be/WBhBkFer4bc?t=1636))
- Ballot is the correct fourth pick; effectively extra 50% for him. (Pulse 2026-10-21, [WBhBkFer4bc 00:27:47](https://youtu.be/WBhBkFer4bc?t=1667))
- Forge speed doubler just burns Lumi for no reason; maybe a future mechanic needs it. (Pulse 2026-10-21, [WBhBkFer4bc 00:08:44](https://youtu.be/WBhBkFer4bc?t=524))
- Slow roast wiz is bugged and not giving time; do not invest until a bug fix. (Pulse 2026-10-21, [WBhBkFer4bc 00:10:17](https://youtu.be/WBhBkFer4bc?t=617))
- Better numbers is only about 1.3x overall damage; people were baited; hold off if not yet bought. (Pulse 2026-10-21, [WBhBkFer4bc 00:13:52](https://youtu.be/WBhBkFer4bc?t=832))
- Daily transfusion gets better the earlier you do it; he regrets not taking it first. (Pulse 2026-10-21, [WBhBkFer4bc 00:18:58](https://youtu.be/WBhBkFer4bc?t=1138))
- Get shrine max level boost to around his level; maybe one more; mainly for Crescent shrine Lumi gain after the next coral upgrade. (Pulse 2026-10-21, [WBhBkFer4bc 00:04:07](https://youtu.be/WBhBkFer4bc?t=247))
- 2x cheaper summoning upgrades per 50 levels is probably good but he is holding off until he needs it. (Pulse 2026-10-21, [WBhBkFer4bc 00:04:39](https://youtu.be/WBhBkFer4bc?t=279))
- Not worth your time in the first couple days of pen archery; leave until week two or three. (Pulse 2026-10-21, [WBhBkFer4bc 00:05:40](https://youtu.be/WBhBkFer4bc?t=340))
- Sushi doubler skipped for now. (Pulse 2026-10-21, [WBhBkFer4bc 00:07:43](https://youtu.be/WBhBkFer4bc?t=463))
- Forge speed boost is the most useless in Menagerie; archer candy kill tech gives 45% chance of ~11 seconds of progress so forge speed is never needed. (Pulse 2026-10-21, [WBhBkFer4bc 00:07:43](https://youtu.be/WBhBkFer4bc?t=463))
- Orion first upgrade cheaper is expensive for about 6x; not worth it for now. (Pulse 2026-10-21, [WBhBkFer4bc 00:10:17](https://youtu.be/WBhBkFer4bc?t=617))
- Even if a cheating button breaks you keep remaining uses; attack and go next for more on later runs. (Pulse 2026-10-21, [WBhBkFer4bc 00:16:56](https://youtu.be/WBhBkFer4bc?t=1016))
- Golden tiles are not good; extra lives only lengthen runs for additive bonuses and are not worth it. (Pulse 2026-10-21, [WBhBkFer4bc 00:17:27](https://youtu.be/WBhBkFer4bc?t=1047))
- Stalk value would fill out the rest of the top ten. (Pulse 2026-10-21, [WBhBkFer4bc 00:23:07](https://youtu.be/WBhBkFer4bc?t=1387))
- Hold onto some unused exotic crop doublers because more exotic crops may come in future. (Pulse 2026-10-21, [WBhBkFer4bc 00:23:38](https://youtu.be/WBhBkFer4bc?t=1418))
- Saffron shaker gives about 42 hours of books instead of one; he'd rank it four or five not three. (Pulse 2026-10-21, [WBhBkFer4bc 00:25:44](https://youtu.be/WBhBkFer4bc?t=1544))
- Most players should take bonus pal multiplier first; he took splonking pal which quadrupled his pal to 1e40. (Pulse 2026-10-21, [WBhBkFer4bc 00:27:47](https://youtu.be/WBhBkFer4bc?t=1667))
- Endgamers going deeper on this shelf upgrade reached about 400 endless summoning versus his 383; only about 20 levels. (Pulse 2026-10-21, [WBhBkFer4bc 00:05:10](https://youtu.be/WBhBkFer4bc?t=310))
- Virus injection is strong but he would rank it about fourth because strongroid is better now though viral injection scales later. (Pulse 2026-10-21, [WBhBkFer4bc 00:18:58](https://youtu.be/WBhBkFer4bc?t=1138))
- Some chose legumes; a code post says land ranks never worked for exotic market. (Pulse 2026-10-21, [WBhBkFer4bc 00:21:33](https://youtu.be/WBhBkFer4bc?t=1293))
- Orion boost brought his value from around e52 to 2.9e51; he considers it a month one or two thing. (Pulse 2026-10-21, [WBhBkFer4bc 00:10:48](https://youtu.be/WBhBkFer4bc?t=648))
- Video covers Luminous Menagerie boosts and doublers; doublers discussed at the end for easy reference. (Pulse 2026-10-21, [WBhBkFer4bc 00:00:00](https://youtu.be/WBhBkFer4bc?t=0))
- Hendo and Stack made a doubler priority tier list on Discord; he thinks it is accurate for this early. (Pulse 2026-10-21, [WBhBkFer4bc 00:13:21](https://youtu.be/WBhBkFer4bc?t=801))
- Night marina bonuses no longer given before unlocking from luminous menagerie; explains artifact and captain XP drop; unlock night marinas as 14th unlock (Pulse 2026-10-21, [zGmPm34UJzs 00:07:05](https://youtu.be/zGmPm34UJzs?t=425))
- Fixed T11 tiny cogs being possible without the menagerie unlock (Pulse 2026-10-21, [zGmPm34UJzs 00:07:35](https://youtu.be/zGmPm34UJzs?t=455))
- Straight extra Lumi boost scales maybe best of all Lumi boosts. (Pulse 2026-10-21, [WBhBkFer4bc 00:01:01](https://youtu.be/WBhBkFer4bc?t=61))
- Research EXP boost is a strong cheap multiplier; level 35 gives 4.5x; about 110 billion currently or ~300 billion on gain setup. (Pulse 2026-10-21, [WBhBkFer4bc 00:02:04](https://youtu.be/WBhBkFer4bc?t=124))
- Research EXP lets you buy nodes E4 (extra Menagerie missions and hourly Lumi) and F4 (baby menagerie Lumi multiplier). (Pulse 2026-10-21, [WBhBkFer4bc 00:02:35](https://youtu.be/WBhBkFer4bc?t=155))
- Cooking speed boost is a very strong multiplier; his meals went from 140s to upper 150s. (Pulse 2026-10-21, [WBhBkFer4bc 00:03:35](https://youtu.be/WBhBkFer4bc?t=215))
- Extra value for all sailing treasure is a big multi; level 5 already 2x; scales slowly. (Pulse 2026-10-21, [WBhBkFer4bc 00:05:40](https://youtu.be/WBhBkFer4bc?t=340))
- Sailing treasure boost gives major increases across captains; costs very high even from minimal investment. (Pulse 2026-10-21, [WBhBkFer4bc 00:06:11](https://youtu.be/WBhBkFer4bc?t=371))
- Slow roast wiz gives 10 minutes of progress per level; 6 points means starting every worship at an hour of progress. (Pulse 2026-10-21, [WBhBkFer4bc 00:09:45](https://youtu.be/WBhBkFer4bc?t=585))
- More multi increases chance of higher multiplier tiles; monumental bonus. (Pulse 2026-10-21, [WBhBkFer4bc 00:14:23](https://youtu.be/WBhBkFer4bc?t=863))
- Final round fury is what the meta revolves around: reach the last life then uncover the board; combines with triple crown hunter and multipliers. (Pulse 2026-10-21, [WBhBkFer4bc 00:14:54](https://youtu.be/WBhBkFer4bc?t=894))
- He would rank final round fury ahead of more multi and tied second with base damage two. (Pulse 2026-10-21, [WBhBkFer4bc 00:15:26](https://youtu.be/WBhBkFer4bc?t=926))
- His ordering: mighty farmer first; final round fury and base damage two tied second; then more multi. (Pulse 2026-10-21, [WBhBkFer4bc 00:15:56](https://youtu.be/WBhBkFer4bc?t=956))
- Daily transfusion equals an extra two runs per day giving 200% of max blood cells or biggest run. (Pulse 2026-10-21, [WBhBkFer4bc 00:18:28](https://youtu.be/WBhBkFer4bc?t=1108))
- His order: daily transfusion then cell mutation then strongroid then viral injection then cell dialysis. (Pulse 2026-10-21, [WBhBkFer4bc 00:19:29](https://youtu.be/WBhBkFer4bc?t=1169))
- Farming doublers can't be selected until they come up in rotation; he has a choice of eight. (Pulse 2026-10-21, [WBhBkFer4bc 00:21:02](https://youtu.be/WBhBkFer4bc?t=1262))
- He agrees free exotic and better exotic are number one and two. (Pulse 2026-10-21, [WBhBkFer4bc 00:21:33](https://youtu.be/WBhBkFer4bc?t=1293))
- He would add two extra upgrades to the list bringing it to seven; if worried wait another week for it to be figured out. (Pulse 2026-10-21, [WBhBkFer4bc 00:26:15](https://youtu.be/WBhBkFer4bc?t=1575))
- Fixed grievance garland ninja knowledge upgrade not giving full bonus of extra funeral flowers; unsure if other funeral flower bug fixed (Pulse 2026-10-21, [zGmPm34UJzs 00:06:35](https://youtu.be/zGmPm34UJzs?t=395))
- Fixed workers comp bonus in combat not displaying for characters 10 11 12; bonus always applied (Pulse 2026-10-21, [zGmPm34UJzs 00:07:05](https://youtu.be/zGmPm34UJzs?t=425))
- Ranking up gives more Lumi boosts so keep mission boost progressing. (Pulse 2026-10-21, [WBhBkFer4bc 00:01:01](https://youtu.be/WBhBkFer4bc?t=61))
- F4 Lumi multiplier is multiplied by rotated square shape past research level 90; it was what held him back from million range. (Pulse 2026-10-21, [WBhBkFer4bc 00:03:05](https://youtu.be/WBhBkFer4bc?t=185))
- Shrine boost is a big additive bonus (140) and scales aggressively; do a level two or three. (Pulse 2026-10-21, [WBhBkFer4bc 00:04:39](https://youtu.be/WBhBkFer4bc?t=279))
- Atoms boost gives plus one level; he says front runners are in the 32-33 range with maybe a couple 34s. (Pulse 2026-10-21, [WBhBkFer4bc 00:11:19](https://youtu.be/WBhBkFer4bc?t=679))
- Extra looney gives +50% additive gains for menagerie at a cost of 15; he says it is a good deal (Pulse 2026-10-21, [zGmPm34UJzs 00:01:33](https://youtu.be/zGmPm34UJzs?t=93))
- Pipsqueak grants +2 Omni Jade for ninja knowledge and boosts Omni Jade effect by +2 levels per day without raising cost; luminous menagerie also gives Omni Jade (Pulse 2026-10-21, [zGmPm34UJzs 00:03:04](https://youtu.be/zGmPm34UJzs?t=184))
- He is saving his choice this week and covering it in weekly videos; wouldn't choose any right now. (Pulse 2026-10-21, [WBhBkFer4bc 00:21:02](https://youtu.be/WBhBkFer4bc?t=1262))
- The Menagerie stamina upgrade means spelunking runs never lose overstim. (Griffy 2026-10-20, [twitch2906208204 00:19:08](https://youtu.be/twitch2906208204?t=1148))
- The new mission is to defeat 25 summoning bosses; he entered it without checking and only got three shells. (Pulse 2026-10-20, [QoNVVZXJwcg 00:08:37](https://youtu.be/QoNVVZXJwcg?t=517))
- Options for extra Lumi: extra loony games (boring, 15-17 hours per rank), doublers, cooking speed, shrines (10% additive loony), atoms; he chose missions. (Pulse 2026-10-20, [QoNVVZXJwcg 00:08:07](https://youtu.be/QoNVVZXJwcg?t=487))
- Luminous Menagerie adds a new tier letting you upgrade statues past superior to a fourth tier so marble stays relevant. (Pulse 2026-10-20, [IWFdzzn5_UY 00:03:33](https://youtu.be/IWFdzzn5_UY?t=213))
- A later spelunking boost in the menagerie is very good; he is about to unlock it. (Pulse 2026-10-19, [DiimMepKdIs 00:05:09](https://youtu.be/DiimMepKdIs?t=309))
- Keep lines one and two approximately level, with a slight bias toward the second. (Pulse 2026-10-19, [DiimMepKdIs 00:06:42](https://youtu.be/DiimMepKdIs?t=402))
- Tech: one character on divinity as two-minute claimer, another character farming kills on a map; claim every two minutes. (Pulse 2026-10-19, [DiimMepKdIs 00:09:45](https://youtu.be/DiimMepKdIs?t=585))
- Treat time multiplier as 0.1 and focus on active kills, divinity and line two; yields 10-30 every 2 minutes versus 100-300 per 6 hours. (Pulse 2026-10-19, [DiimMepKdIs 00:10:15](https://youtu.be/DiimMepKdIs?t=615))
- Players push around 300-400 cost for about 50-60x divinity points; it scales infinitely, so depends on how much you tolerate claiming. (Pulse 2026-10-19, [DiimMepKdIs 00:10:46](https://youtu.be/DiimMepKdIs?t=646))
- Bonus ballot makes singularity multiple times more effective for the next 6d 21h 20m; do 2-minute claims then forget it for months. (Pulse 2026-10-19, [DiimMepKdIs 00:12:19](https://youtu.be/DiimMepKdIs?t=739))
- Singularity two-minute claiming is one of the most important things to do in the current meta. (Pulse 2026-10-19, [DiimMepKdIs 00:12:49](https://youtu.be/DiimMepKdIs?t=769))
- Resource is very limited, so hold onto the balls as much as possible. (Pulse 2026-10-19, [DiimMepKdIs 00:15:56](https://youtu.be/DiimMepKdIs?t=956))
- Definitely Lumi and Marble, maybe Golden Ball and Class, probably not Artifact, super maybe Croc; strong buffs in the Golden Ball shop. (Pulse 2026-10-19, [DiimMepKdIs 00:16:57](https://youtu.be/DiimMepKdIs?t=1017))
- Only need round 250 for max bonuses, done in about 3 minutes; Action Pigeon explained the cheese on Discord. (Pulse 2026-10-19, [DiimMepKdIs 00:19:31](https://youtu.be/DiimMepKdIs?t=1171))
- New collider atom is very expensive but a fat additive increase to Lumi gains, very much worth it early. (Pulse 2026-10-19, [DiimMepKdIs 00:27:44](https://youtu.be/DiimMepKdIs?t=1664))
- Getting singularity mode is better than saving for the next Lumi gains tier; if choosing between A and Lumi gains, pick Lumi gains. (Pulse 2026-10-19, [DiimMepKdIs 00:29:17](https://youtu.be/DiimMepKdIs?t=1757))
- Pink jellyfish depends on coins, so coin farming matters; gives 8 shells and a healthy bonus to Lumi gains. (Pulse 2026-10-19, [DiimMepKdIs 00:30:18](https://youtu.be/DiimMepKdIs?t=1818))
- Yellow jellyfish meta: put all points into construction rate; change DKs' and tiny cons' directions to build rate. (Pulse 2026-10-19, [DiimMepKdIs 00:30:48](https://youtu.be/DiimMepKdIs?t=1848))
- Luminous Menagerie and Total Menagerie tome entries give almost 1,000 points; getting in could snipe you into the next tier in this PvP mechanic. (Pulse 2026-10-19, [DiimMepKdIs 00:36:56](https://youtu.be/DiimMepKdIs?t=2216))
- Shortcut cannot be used in manic depths, so it does not help manic mode. (Pulse 2026-10-19, [DiimMepKdIs 00:04:39](https://youtu.be/DiimMepKdIs?t=279))
- Night marina artifact chance bonus appears bugged, giving about 1.5-1.6x instead of presumably 537x; maybe skip until confirmed. (Pulse 2026-10-19, [DiimMepKdIs 00:22:06](https://youtu.be/DiimMepKdIs?t=1326))
- Once a day click read together to get one super read per cavern based on total reads of all time. (Pulse 2026-10-19, [DiimMepKdIs 00:32:51](https://youtu.be/DiimMepKdIs?t=1971))
- Blue jellyfish takes all your ladles wherever they are, even locked or in storage; careful since Glambo needs ladles. (Pulse 2026-10-19, [DiimMepKdIs 00:34:24](https://youtu.be/DiimMepKdIs?t=2064))
- Green jellyfish turns 12 of the 0.1% name tags into 0.01% tags; pure swag, don't bother unlocking for most players. (Pulse 2026-10-19, [DiimMepKdIs 00:35:55](https://youtu.be/DiimMepKdIs?t=2155))
- Extra income from new boats lets you level speed and loot a lot; worth a couple of rotations. (Pulse 2026-10-19, [DiimMepKdIs 00:01:01](https://youtu.be/DiimMepKdIs?t=61))
- Fourth line gives AFK-claim time elapsed for all AFK gains but is very expensive; found worthless while points are scarce, ignore for now. (Pulse 2026-10-19, [DiimMepKdIs 00:06:42](https://youtu.be/DiimMepKdIs?t=402))
- Time-elapsed multiplier doesn't scale hard enough for time invested; ignore it, focus on active kills and divinity points. (Pulse 2026-10-19, [DiimMepKdIs 00:08:14](https://youtu.be/DiimMepKdIs?t=494))
- Clam works scales to 12 though game doesn't show it; 12th buff is extra power, which he's pushing toward. (Pulse 2026-10-19, [DiimMepKdIs 00:12:49](https://youtu.be/DiimMepKdIs?t=769))
- Reached 9 through 11 quickly; level 12 expected to take about half a week to a week. (Pulse 2026-10-19, [DiimMepKdIs 00:12:49](https://youtu.be/DiimMepKdIs?t=769))
- Pollen Faction gives more pearls, accelerating the mechanic; the upgrade to care about until later upgrades. (Pulse 2026-10-19, [DiimMepKdIs 00:13:21](https://youtu.be/DiimMepKdIs?t=801))
- Active clam work is one of the better things to do right now; definitely get on it. (Pulse 2026-10-19, [DiimMepKdIs 00:14:23](https://youtu.be/DiimMepKdIs?t=863))
- Let fight to round about 130-150, then toggle high performance off to explode the round count. (Pulse 2026-10-19, [DiimMepKdIs 00:19:00](https://youtu.be/DiimMepKdIs?t=1140))
- Max shiny level multiplies shiny income; priority one is getting faster shinies up, then meals bonuses, then others. (Pulse 2026-10-19, [DiimMepKdIs 00:20:01](https://youtu.be/DiimMepKdIs?t=1201))
- Royal guardian early line construction compounding out posting can be set to construction for 6.6x build rate. (Pulse 2026-10-19, [DiimMepKdIs 00:31:19](https://youtu.be/DiimMepKdIs?t=1879))
- Raise requirement to get points, keep feeding construction rate for a day or two, then reset to get all points back. (Pulse 2026-10-19, [DiimMepKdIs 00:31:19](https://youtu.be/DiimMepKdIs?t=1879))
- Cheese setup: Rattler, Looter, Refiller, Burger at the front, Defender and Badom; mechanic is trivialized. (Pulse 2026-10-19, [DiimMepKdIs 00:18:29](https://youtu.be/DiimMepKdIs?t=1109))
- Suggests 2x on construction then the rest on Lumi, though all Lumi or more construction is fine; flaggy rate still needed. (Pulse 2026-10-19, [DiimMepKdIs 00:31:50](https://youtu.be/DiimMepKdIs?t=1910))
- Night arenas bonus does not appear to be working correctly; explained later. (Pulse 2026-10-19, [DiimMepKdIs 00:01:32](https://youtu.be/DiimMepKdIs?t=92))
- Shortcut maybe useful in CD Meadow and Rustbell, but from Blushbit onwards you have stamina to spare so skip it. (Pulse 2026-10-19, [DiimMepKdIs 00:03:37](https://youtu.be/DiimMepKdIs?t=217))
- Video covers only the center unlock column of Luminous Menagerie; boosts and doublers get a separate video. (Pulse 2026-10-19, [DiimMepKdIs 00:00:00](https://youtu.be/DiimMepKdIs?t=0))
- Remaining unlocks aren't relevant to most players now; he'll cover them later as the meta shifts. (Pulse 2026-10-19, [DiimMepKdIs 00:37:26](https://youtu.be/DiimMepKdIs?t=2246))
- Shortcut every 50 depths works as a checkpoint at the start of the next run, not mid-run, letting you skip floors. (Pulse 2026-10-19, [DiimMepKdIs 00:02:05](https://youtu.be/DiimMepKdIs?t=125))
- Singularity line one transmutes divinity points into singularity spirals. (Pulse 2026-10-19, [DiimMepKdIs 00:05:39](https://youtu.be/DiimMepKdIs?t=339))
- First line multiplies divinity points by a huge amount; he currently gets 41x. (Pulse 2026-10-19, [DiimMepKdIs 00:06:09](https://youtu.be/DiimMepKdIs?t=369))
- Line two raises the base value of transmute based on divinity points, currently 3.4x higher. (Pulse 2026-10-19, [DiimMepKdIs 00:06:09](https://youtu.be/DiimMepKdIs?t=369))
- Third line is just extra divinity XP; not much to talk about. (Pulse 2026-10-19, [DiimMepKdIs 00:06:42](https://youtu.be/DiimMepKdIs?t=402))
- Spirals come from divinity points times line-two multiplier, plus active kills which are a big component. (Pulse 2026-10-19, [DiimMepKdIs 00:07:12](https://youtu.be/DiimMepKdIs?t=432))
- Cross Culting reduces first-page cost for each respective buff you have on the second page. (Pulse 2026-10-19, [DiimMepKdIs 00:13:51](https://youtu.be/DiimMepKdIs?t=831))
- Arcade balls for arcade omega are farmed like prisma fragments from arcane cultist; one-in chance scales aggressively with no way to reduce it yet. (Pulse 2026-10-19, [DiimMepKdIs 00:15:56](https://youtu.be/DiimMepKdIs?t=956))
- Crucible mode is back in the World 4 arena; click it to change the round indicator. (Pulse 2026-10-19, [DiimMepKdIs 00:17:59](https://youtu.be/DiimMepKdIs?t=1079))
- Daily he dumps all ladles on the meal with the lowest remaining time; corn dog got two level ups. (Pulse 2026-10-19, [DiimMepKdIs 00:34:54](https://youtu.be/DiimMepKdIs?t=2094))
- Bonuses from meals strongest; multi-kill per tier is nice; drop bonus is negligible at maybe 80 total but adds to drop rate. (Pulse 2026-10-19, [DiimMepKdIs 00:20:32](https://youtu.be/DiimMepKdIs?t=1232))
- New flare type pushes elegance flare for Royal Guardian, letting you push statues like Fece and dragon further. (Pulse 2026-10-19, [DiimMepKdIs 00:29:17](https://youtu.be/DiimMepKdIs?t=1757))
- Red jellyfish: reads after unlocking feed into seven columns, one per cavern. (Pulse 2026-10-19, [DiimMepKdIs 00:32:20](https://youtu.be/DiimMepKdIs?t=1940))
- Only likely use of shortcut is Pebble Cove where you're capped at three characters, or if stamina is limited. (Pulse 2026-10-19, [DiimMepKdIs 00:03:06](https://youtu.be/DiimMepKdIs?t=186))
- Non-paying players cannot reach the menagerie rank boost on the old jellyfish map; it is needed to pump Lumi gains. (Pulse 2026-10-18, [d5rlLej6x8U 00:05:05](https://youtu.be/d5rlLej6x8U?t=305))
- Sit on construction rate for a day or two then reset since it gives all points back and doesn't reset the timer. (Pulse 2026-10-18, [d5rlLej6x8U 00:08:38](https://youtu.be/d5rlLej6x8U?t=518))
- Combined sources plus the multiplier should push him to around a million Lumi per hour; front runners are at about 1M/hour. (Pulse 2026-10-18, [d5rlLej6x8U 00:20:27](https://youtu.be/d5rlLej6x8U?t=1227))
- What holds him back from 1M Lumi per hour is a multiplier in the second row where he has 2 of 4 points; will get another after tournament. (Pulse 2026-10-18, [d5rlLej6x8U 00:19:24](https://youtu.be/d5rlLej6x8U?t=1164))
- Yellow jellyfish respec gives everything back with no need to regrind and no downside to experimenting; points split however you want. (Pulse 2026-10-18, [d5rlLej6x8U 00:08:38](https://youtu.be/d5rlLej6x8U?t=518))
- The 96% yellow jellyfish Lumi bonus is additive and significant; he had skipped it. (Pulse 2026-10-18, [d5rlLej6x8U 00:18:21](https://youtu.be/d5rlLej6x8U?t=1101))
- He put most points into Lumi rates plus 2x construction; unsure it is optimal. (Pulse 2026-10-18, [d5rlLej6x8U 00:09:08](https://youtu.be/d5rlLej6x8U?t=548))
- New zuper bit node in gaming gives 25% extra lumi gains (Pulse 2026-10-16, [NEQ-qRLEfC4 00:09:16](https://youtu.be/NEQ-qRLEfC4?t=556))
- Focus on increasing lumi gains first since it shrinks time to reach the new mechanics (Pulse 2026-10-16, [NEQ-qRLEfC4 00:09:16](https://youtu.be/NEQ-qRLEfC4?t=556))
- Early upgrades on the right are cheap and multiply lumi gains and mission access so get a couple first (Pulse 2026-10-16, [NEQ-qRLEfC4 00:09:47](https://youtu.be/NEQ-qRLEfC4?t=587))
- Menagerie artifacts are cheap and you should buy them almost immediately (Pulse 2026-10-16, [NEQ-qRLEfC4 00:10:19](https://youtu.be/NEQ-qRLEfC4?t=619))
- Read the whole patch notes before ranking up Menagerie since older content additions boost the Menagerie (Pulse 2026-10-16, [NEQ-qRLEfC4 00:01:01](https://youtu.be/NEQ-qRLEfC4?t=61))
- Top 0.01% name tag is earned by maxing menagerie unlocks and depositing 12 0.1% name tags to gallery; cosmetic only (Pulse 2026-10-16, [NEQ-qRLEfC4 00:03:04](https://youtu.be/NEQ-qRLEfC4?t=184))
- Early on lumi gains are very low and this limits progress; fix it via research and other sources (Pulse 2026-10-16, [NEQ-qRLEfC4 00:08:13](https://youtu.be/NEQ-qRLEfC4?t=493))
- Missions are on the left and you get more missions by clicking on the right-hand side (Pulse 2026-10-16, [NEQ-qRLEfC4 00:08:13](https://youtu.be/NEQ-qRLEfC4?t=493))
- Research E4 node gives extra lumi gains and extra missions which is a big blocker; pay-to-win pack gives about five more (Pulse 2026-10-16, [NEQ-qRLEfC4 00:08:45](https://youtu.be/NEQ-qRLEfC4?t=525))
- F4 is a pretty good direct multiplier to lumi gains (Pulse 2026-10-16, [NEQ-qRLEfC4 00:08:45](https://youtu.be/NEQ-qRLEfC4?t=525))
- Bring new currency up to the inventory row under the OK button and spam click to fill an entire page (Pulse 2026-10-16, [NEQ-qRLEfC4 00:11:50](https://youtu.be/NEQ-qRLEfC4?t=710))
- Skipping floors via shortcuts might miss chances for extra elixirs which are critical to every Spelunking setup (Pulse 2026-10-16, [NEQ-qRLEfC4 00:10:19](https://youtu.be/NEQ-qRLEfC4?t=619))
- Luminous Menagerie is a major new patch feature and requires having progressed into World 7 to unlock (Pulse 2026-10-16, [NEQ-qRLEfC4 00:00:00](https://youtu.be/NEQ-qRLEfC4?t=0))
- Menagerie unlocks a new sailing artifact tier and a new sailing boat type (Pulse 2026-10-16, [NEQ-qRLEfC4 00:00:31](https://youtu.be/NEQ-qRLEfC4?t=31))
- Menagerie unlocks a new Coral Kid divinity upgrade (Pulse 2026-10-16, [NEQ-qRLEfC4 00:00:31](https://youtu.be/NEQ-qRLEfC4?t=31))
- Menagerie unlocks a way to streamline Spelunking page readings (Pulse 2026-10-16, [NEQ-qRLEfC4 00:00:31](https://youtu.be/NEQ-qRLEfC4?t=31))
- 25 upgradeable menagerie bonuses include research EXP gain multi and gaming pellets and exotic market doublers and forge speed multi (Pulse 2026-10-16, [NEQ-qRLEfC4 00:01:01](https://youtu.be/NEQ-qRLEfC4?t=61))
- New monster Magni Pufferfish found at the Molten Edge which is currently the last World 7 map (Pulse 2026-10-16, [NEQ-qRLEfC4 00:01:01](https://youtu.be/NEQ-qRLEfC4?t=61))
- New card from Magni Pufferfish gives a passive boost to Lumi gains (Pulse 2026-10-16, [NEQ-qRLEfC4 00:01:01](https://youtu.be/NEQ-qRLEfC4?t=61))
- Two new research grid upgrades E4 and F4 added (Pulse 2026-10-16, [NEQ-qRLEfC4 00:02:33](https://youtu.be/NEQ-qRLEfC4?t=153))
- New gem shop bundles added but Omega balls and new doublers are not bundle exclusive and can be earned playing Menagerie (Pulse 2026-10-16, [NEQ-qRLEfC4 00:03:04](https://youtu.be/NEQ-qRLEfC4?t=184))
- Coral Kid first bonus now displayed as multiplier notation since it was a true multiplier shown as additive (Pulse 2026-10-16, [NEQ-qRLEfC4 00:07:11](https://youtu.be/NEQ-qRLEfC4?t=431))
- Next patch on Friday will need more money for the luminous menagerie so keep track of money (Pulse 2026-10-16, [R2Tm1pY_1Ls 00:01:01](https://youtu.be/R2Tm1pY_1Ls?t=61))
- Research notes and the baby menagerie are good for Lumi gains (Pulse 2026-10-16, [wL0qRyP7GGU 00:08:43](https://youtu.be/wL0qRyP7GGU?t=523))
- Have E4 maxed before investing in the menagerie since it adds Lumi gains and more missions (Pulse 2026-10-16, [wL0qRyP7GGU 00:08:43](https://youtu.be/wL0qRyP7GGU?t=523))
- Menagerie unlocks include cooking ladle use and a Spelunking shortcut system (Pulse 2026-10-16, [NEQ-qRLEfC4 00:00:31](https://youtu.be/NEQ-qRLEfC4?t=31))
- Menagerie has an ever-growing list of 25 missions that rank up the Menagerie and unlock more missions and bonuses and content (Pulse 2026-10-16, [NEQ-qRLEfC4 00:00:00](https://youtu.be/NEQ-qRLEfC4?t=0))
- 25 unique bonuses to buy that add gameplay mechanics to explore rather than being mere stat bonuses (Pulse 2026-10-16, [NEQ-qRLEfC4 00:00:31](https://youtu.be/NEQ-qRLEfC4?t=31))
- New Omega arcade upgrades give additional 3x that stacks with Super 2x and cost two Omega balls each earned from Menagerie (Pulse 2026-10-16, [NEQ-qRLEfC4 00:01:32](https://youtu.be/NEQ-qRLEfC4?t=92))
- New dancing coral bought with gilded coral dropped by Magni Puffin gives lumi gains based on crescent shrine level (Pulse 2026-10-16, [NEQ-qRLEfC4 00:02:33](https://youtu.be/NEQ-qRLEfC4?t=153))
- Spelunking shortcut system gives a shortcut every 50 depths which presumably skips floors (Pulse 2026-10-16, [NEQ-qRLEfC4 00:10:19](https://youtu.be/NEQ-qRLEfC4?t=619))
- Divinity points can be transmuted into singularity spirals; also time elapsed from claiming a divinity AFK and a divinity point multi (Pulse 2026-10-16, [NEQ-qRLEfC4 00:11:20](https://youtu.be/NEQ-qRLEfC4?t=680))
- Vial tech gets you vials; the new vial also increases lumi gains (Pulse 2026-10-16, [NEQ-qRLEfC4 00:12:21](https://youtu.be/NEQ-qRLEfC4?t=741))
- Challenge: achieve 200 endless summoning victories, four pips along. (Pulse 2026-10-14, [NlppEKJNCZM 00:11:45](https://youtu.be/NlppEKJNCZM?t=705))
- Challenge: reach 1000 worship levels; he has neglected worship. (Pulse 2026-10-14, [NlppEKJNCZM 00:11:45](https://youtu.be/NlppEKJNCZM?t=705))
- Challenge: reach god rank 20, the second pip, so ranks one and zero presumably lower. (Pulse 2026-10-14, [NlppEKJNCZM 00:12:15](https://youtu.be/NlppEKJNCZM?t=735))
- Challenge: level up turkey meal to 140. (Pulse 2026-10-14, [NlppEKJNCZM 00:12:15](https://youtu.be/NlppEKJNCZM?t=735))
- Entire system accessible via World 7 town for a few weeks; after that you need to reach the proper map by beating the ancient fish. (Pulse 2026-10-14, [NlppEKJNCZM 00:14:46](https://youtu.be/NlppEKJNCZM?t=886))
- Challenge: reach a worker class, probably eight or nine in clam works, text cut off. (Pulse 2026-10-14, [NlppEKJNCZM 00:12:15](https://youtu.be/NlppEKJNCZM?t=735))
- Pre-stacking obol recycle fragments isn't worth it because a number will multiply dramatically, increasing fragments anyway. (Pulse 2026-10-14, [NlppEKJNCZM 00:15:16](https://youtu.be/NlppEKJNCZM?t=916))
- Luminous Menagerie is a major patch of proper endgame content, giving new content and multiplicative boosts for pushing old content. (Pulse 2026-10-14, [NlppEKJNCZM 00:01:01](https://youtu.be/NlppEKJNCZM?t=61))
- Over 20 new additions: new artifact, coral kid upgrades, clan works upgrades, new vial, new coral reef fish; around 26 listed. (Pulse 2026-10-14, [NlppEKJNCZM 00:01:31](https://youtu.be/NlppEKJNCZM?t=91))
- Six small jellyfish each with own system, including one that helps read Spelunking pages and another that auto uses the ladle. (Pulse 2026-10-14, [NlppEKJNCZM 00:02:01](https://youtu.be/NlppEKJNCZM?t=121))
- Expects Luminous Menagerie to work something like Equinox and the Button, going by what he has seen. (Pulse 2026-10-14, [NlppEKJNCZM 00:01:31](https://youtu.be/NlppEKJNCZM?t=91))
- Menagerie has button/equinox style challenges; god rank 20 is a second or third pip, so lower god rank challenges likely come first. (Pulse 2026-10-14, [NlppEKJNCZM 00:10:15](https://youtu.be/NlppEKJNCZM?t=615))
- Six more jellyfish presumably make up the Luminous Menagerie part; details to be figured out later. (Pulse 2026-10-14, [NlppEKJNCZM 00:05:34](https://youtu.be/NlppEKJNCZM?t=334))
- Holo trunk appears to be the doubler; unsure if exactly double or whether the double can be buffed. (Pulse 2026-10-14, [NlppEKJNCZM 00:10:45](https://youtu.be/NlppEKJNCZM?t=645))
- New currency is spent on upgrades like cooking speed; progressing areas of the account gives the currency or boosts its generation. (Pulse 2026-10-14, [NlppEKJNCZM 00:11:15](https://youtu.be/NlppEKJNCZM?t=675))
- Right-hand upgrades are likely spelunk auto read, a new tier of sailing artifacts, and the coral kid divinity mechanic. (Pulse 2026-10-14, [NlppEKJNCZM 00:12:45](https://youtu.be/NlppEKJNCZM?t=765))
- Pink jellyfish gives plus one shell and boosts Lumi gains; requires significant cash in a new coin type. (Pulse 2026-10-14, [NlppEKJNCZM 00:12:45](https://youtu.be/NlppEKJNCZM?t=765))
- Scourge is unknown, maybe a new minigame mechanic. (Pulse 2026-10-14, [NlppEKJNCZM 00:13:46](https://youtu.be/NlppEKJNCZM?t=826))
- Crucible mode unknown; the sword looks like an altered bravery sword, best guess bravery, probably a World 7 thing. (Pulse 2026-10-14, [NlppEKJNCZM 00:14:16](https://youtu.be/NlppEKJNCZM?t=856))
- Silver jellyfish relates to opals: possibly a fragment multiplier and a multiplier to auto recycle. (Pulse 2026-10-14, [NlppEKJNCZM 00:14:16](https://youtu.be/NlppEKJNCZM?t=856))
- Silver jellyfish auto recycle doesn't require interacting with the jellyfish, so fragments can be farmed without reaching the final map. (Pulse 2026-10-14, [NlppEKJNCZM 00:14:46](https://youtu.be/NlppEKJNCZM?t=886))
<!-- CLAIMS:END -->
