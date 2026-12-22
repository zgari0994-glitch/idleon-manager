---
name: ore_munchers
description: "W1 Ore Munchers + Resource Fund + ore cards (Dec 13 mining patch): what they feed, order, map locks, claims"
world: W1
guide_written: 2026-12-21
---
# Ore Munchers and Resource Fund

## Zack's corrections (beat creators and math)
- 2026-12-22: mining level is not a blocker. He can get any character to about 200 with roughly a minute of active mining on the newer maps. Never give "level too low" as the reason for a park: say where you want them and he'll level them.

## Goal
- Lunarite to rank 5, then 15, then 25. Live: `model/muncher_review.py`.

## How it works (mechanics, multipliers, formulas; cite source)
- 7 maps, 7 munchers, 5 upgrades each. Rank unlocks upgrades 3, 4, 5 at ranks 5, 15, 25 (game code N.js, read 2026-12-21).
- EXP = hours parked on that map x EXP per hour. Any character counts, mining efficiency doesn't matter (N.js, AFK claim code). Rank-ups are claimed by hand at the muncher, extra EXP carries over.
- EXP to next rank = rank squared + 5 x 1.12^rank + 3 x rank (N.js ExpReq).
- Map locks are Mining level: Lunarite 100, Vampirium 200, Evermere 350, Bauble 500, Topazium 750, Behemoure 1000 (save data, KillsLeft2Advance; my read of the field).
- AFK gains past 100% are squashed hard on these maps, so AFK gear is wasted there (Toolbox, N.js AFK_Hardmode). Candy doesn't work (Pulse 2026-12-13 pPqPDlPBITI).

## What each one feeds
- Sparkie: mining EXP, muncher EXP, artifact find (rank 5), Equinox fill (15), bits (25).
- Lunarite: mining efficiency, cheaper feeding, Spelunking power (5), Research EXP (15), bones + dust + tachyons (25).
- Vampirium: mining EXP, muncher EXP, stealth (5), cooking mastery (15), Minehead currency (25).
- Evermere: mining efficiency, half-price feeding, sushi (5), essence (15), Lumi (25).
- Bauble: mining EXP, muncher EXP, Orion/Poppy/Bubba (5), jelly blood (15).

## What matters at each stage
- Order: Resource Fund, munchers, cards (Pulse 2026-12-16 hWKYgS0ALBk).
- Here now (Late W7): Lunarite first. It feeds the three systems furthest behind (Tesseract, Compass, Grimoire) at rank 25 and Spelunking at rank 5. My read on which muncher first; Pulse points at munchers 2 and 4 too (Lunarite and Evermere, 2026-12-13 8rWDeyiFR6A).

## Tricks
- Wind Walker mode opens these portals with dust, so Tacular can reach maps above his mining level (Pulse 2026-12-15 FuHvqqMZ-DQ). Two-minute claims on the last maps give 4 slab items.
- Ores not spawning: Arcane Cultist respawn talent (same video).

## What to skip
- Mega Sparkie Magnate in the fund for now: 1M Sparkie for forge speed (my read).

## Links
- Feeds -> [[sailing]], [[spelunk]], [[research]], [[grimoire]], [[compass]], [[tesseract]], [[gaming]], [[equinox]], [[cooking]], [[menagerie]]
- Fed by <- [[arcade]] (muncher EXP), [[cards]] (ore cards), [[research]] (grid K2)

## Patch changes
- 2026-12-13: added. 2026-12-18: outposts on these maps reset, grid K2 gives muncher EXP, event shop has 3x cheaper feeding (Lil Sack, 70 points, Zack owns it as of 2026-12-21) until Jan 4 (Pulse DdftnHkzXko).

## History and lessons
- 2026-12-22: the park pick used Mining 100+ as a wall, so leveling everyone would have pulled all 11 off the monuments. Now 5 on Lunarite, 6 on monuments by choice (my read), keeping whoever is already on a muncher map.
- 2026-12-21: nothing in the system knew about this patch: the videos sat untagged and AutoReview doesn't rate it. New patch videos get read before the main goal is picked.

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (48, newest first)
### 2026
- K2 is the most southern research square so far; all mining and munchers earn more XP for rank up. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- Arcade has new bonuses: ore muncher XP in shop and mining efficiency and mining XP gain; the XP gain seems updated or a new type. (Pulse 2026-12-17, [Y_TWIBKezKM 0:0](https://youtu.be/Y_TWIBKezKM?t=0))
- All muncher EXP is great; multi is huge and paying off; at minimum A minus (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- Later mining caverns need extremely high mining efficiency, around E69. (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- With the new patch, AFK time is best spent sitting on the new mining maps. (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- Do the Resource Fund first, then Ore Munchers, then the new cards; all three are fantastic. (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- New all muncher bonus gives a true multi to click gains so pushing click week is worth it again (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- Molt Melt clicker multi is worth reaching before clicker week for more Orion and Poppy megas. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- New mining efficiency makes 50 plus Motherlode layers doable; keep one character pushing it. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Wind Walker mode opens the new cavern portals with dust, reaching maps above your mining level. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Two-minute claims on the last new maps unlock four slab items. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Go cavern by cavern for the new ore cards; Sparkie and Flintil can reach six stars with cardifiers. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- The Resource Fund is incredibly good; buy any upgrade as soon as you can. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- From munchers, prioritize mining EXP gain and mining efficiency first. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- If ore nodes do not appear, use the Arcane Cultist respawn talent. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Use Icing Ironbite stacks and Golden Peanuts for mining efficiency, at least on warriors. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Later ore muncher upgrades include artifact find chance multiplier and Equinox bar fill rate. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Windwalker mode cavern portals only need little dust; lets you enter maps beyond your level including the final map and ore munchers. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Cards past Celestium take unbelievably long to raise; skip for now and revisit later when there is spare time. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Focus the boggle ore muncher map and malt melt with grilled onions for clicker multiplier ahead of clicker week. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Lunarite card is more difficult to level than Sparky/Flintor; Celestium will take a hot minute. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Efficiency too low to get things done but you can access ore munchers and AFK there for a head start. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Split characters relatively equally across the new maps to rank up munchers through AFK hours. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Do the Resource Fund first; it is an enormous mining efficiency jump. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Focus the second and fourth munchers for their mining efficiency multi. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- The new ore cards are extremely strong multis. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Time candies do not work on the new mining maps; they must be active or AFK. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- A later map needs mining level 350. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Split characters evenly across the new maps to rank munchers while warriors push new maps. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- The mining minigame on later nodes gives a lot of ore. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Resource fund: talk to Mr. Piggybank to trade resources for skill improvements and class bonuses. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- New arcade rotation includes a new all-muncher bonus; the Omega version gives 2.5x. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Resource fund costs scale dramatically but early levels can be done right away; class parts also doable now but focus on mining parts. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Ore munchers are new NPCs on the new maps; you feed them new ore types and they give bonuses such as mining XP gain. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Munchers gain EXP when you AFK in their map; leveling them reduces their feeding costs; deeper upgrades give bonuses to the rest of the game. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- More resource fund stuff for other core skills will come on top. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Resource fund costs resources, has hundreds of bonuses, and includes early ores; he plans a deep-dive video. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Map 1 muncher bonuses: artifact chance multi and equinox bar and bit multi. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Map 2 muncher bonuses: spelunking power multi and research XP and OG masterclass multi. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Map 3 muncher bonuses: ninja stealth multi and cooking mastery XP multi and mindhead currency multi. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Map 4 muncher bonuses: sushi book multi and essence multi and Lumi multi. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Map 5 muncher bonuses: all cooker game multi and jelly blood multi plus a placeholder. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Map 6 muncher has muncher cost reduction and three placeholders. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Map 7 muncher has mining efficiency multi and muncher XP plus three placeholders. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Seven new W1 mining maps each have an Ore Muncher with five multiplier bonuses for the rest of the game. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Fourteen new ore cards each give a mining multiplier, plus a new skill EXP card set. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- He saw no new stamps or bribes; the big thing is the resource fund. (Pulse 2026-12-13, [pPqPDlPBITI 0:0](https://youtu.be/pPqPDlPBITI?t=0))
- Starting somewhat simple with the resource fund to gauge player feedback; a super simplistic approach but meaty. (Pulse 2026-11-25, [P5GrP_nwnqA 0:0](https://youtu.be/P5GrP_nwnqA?t=0))
<!-- CLAIMS:END -->
