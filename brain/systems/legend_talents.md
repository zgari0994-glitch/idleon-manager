---
name: legend_talents
guide_written: 2026-12-22
description: Legend Talents: state, how it works, links, plan, today
---
# Legend Talents

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/legend-talents (guide L165)
- AutoReview: Legend Talents
- Planner: model/w7minis.py
- Creator rows: 310
- Findings: none
- Open gaps: 27: Held until transcripts reviewed; Blue Ribbon was an AutoReview target, not Griffy-certified
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 4 2026-11-27 (save 20261127T2212): not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Spend legend points down the Pulse tier list (S/A first), skip D tier"
coverage: sourced
ladder:
  - {tier: 1, target: "Inevitable Builder 2 -> 3 (Pulse A)", source: "Pulse", date: "2026-09-25"}
  - {tier: 2, target: "Picasso Gaming 4 -> 5 (Pulse A)", source: "Pulse", date: "2026-09-25"}
  - {tier: 3, target: "Best Story Ever Told 0 -> 3 (Pulse A)", source: "Pulse", date: "2026-09-25"}
objective: {rung: 1, now: 2, target: 3, eta_days: null}
check: {cadence: weekly, who: "Autisticles", look_at: "legend points left to spend"}
buffs:
  - {source: "legend talent points", world: 7, owned: true, now: 58, next: null, owner: "Autisticles"}
triggers:
  - {when: "points left > 0", then: "next rung"}
  - {when: "Zack finishes transcript review", then: "re-decide hold"}
  - {when: "legend points come up or are spendable", then: "full pick list from everything (tiers, goal chain, blockers), Zack 2026-11-27"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Next point: Inevitable Builder 3/3 (Construction slot, 2.5x faster)", stat: "construction", gain_pct: null, unblocks: [], source: "Pulse", active_min: 1, wait_hr: null, cost: null, urgent: false}
# Superb Gallerium is Pulse D: skip. Parser reads owned 58, spent 68, left -10: doesn't add up (needs fix).
```
<!-- GOAL:END -->

## How it works
- 92 points on save 20261222T1325, 3 unspent. Whether points can be moved later isn't checked in game.

## What matters at each stage
- S tier (Pulse UrAwekQpjOE): Super Talent Points, Obsolete No More, Shopping Spree, Familiar Firesale, cards, Wowa Woowa. All done.
- Now: Midusian Appetite, B+ (Pulse UrAwekQpjOE 00:40:10), best of what's open.
- Later: Minehead My Beloved and Two Time Jelly Operation. They don't show in game until the Menagerie unlock at rank 23 (Toolbox menagerie unlock 14). Rank 33 adds +3 max to some talents.

## What to skip
- Big Sig Fig, gold charms, blessing luck: C tier. Lab EXP: only if your EXP is broken (Pulse UrAwekQpjOE).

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
# T254 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above (Pulse tier list 2026-09-25)
# Save 20261220T1548: Inevitable Builder 3/3, Picasso Gaming 5/5, Best Story Ever Told 3/3; legend points 90 owned, 89 spent, 1 left (parser now adds up)
# FLAGS for spec review (ladder not changed): r1, r2, r3 all passed; objective stale (Inevitable Builder 3, not 2); buff "now 58" stale (90 owned). The ladder has no rung past Best Story Ever Told, so the 1 spare point has no sourced row here
stages:
  - {stage: "Early W7", label: "Inevitable Builder 2 -> 3 (Pulse A)", note: "Ladder r1; Construction slot, 2.5x faster", source: "Pulse", date: "2026-09-25",
     drivers: [{name: "Inevitable Builder level", data: "account.legendTalents.talents.13.level", target: 3}]}
  - {stage: "Mid W7", label: "Picasso Gaming 4 -> 5 (Pulse A)", note: "Ladder r2", source: "Pulse", date: "2026-09-25",
     drivers: [{name: "Picasso Gaming level", data: "account.legendTalents.talents.35.level", target: 5}]}
  - {stage: "Late W7", label: "Best Story Ever Told 0 -> 3 (Pulse A)", note: "Ladder r3; skip D tier (Superb Gallerium)", source: "Pulse", date: "2026-09-25",
     drivers: [{name: "Best Story Ever Told level", data: "account.legendTalents.talents.28.level", target: 3}, {name: "Legend points spent", data: "account.legendTalents.pointsSpent"}, {name: "Legend points left", data: "account.legendTalents.pointsLeftToSpend"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (275, newest first)
### 2026
- Fixed Obsidian Artifact from sailing not giving a seventh legend talent point at verisimilitude tier. (Pulse 2026-12-18, [DdftnHkzXko 0:0](https://youtu.be/DdftnHkzXko?t=0))
- Two spare points; put them in Superb Galerium (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Put spare Legend Talent points into Superb Gallerium first. (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Next big unlock is boost to legend talents which is significant; first strike doubles for wizard is just okay; max flare level is good. (Pulse 2026-11-12, [6sAjlzBW2sk 00:11:47](https://youtu.be/6sAjlzBW2sk?t=707))
- Fixed legend talent printer multi that wasn't giving its full bonus (Pulse 2026-11-01, [7EkdEAkWYng 00:04:06](https://youtu.be/7EkdEAkWYng?t=246))
- During a dead week he would do Spelunking and glimmer and level characters to hit breakpoints and push legend talents like Equinox bar. (Pulse 2026-10-31, [_wJJ9siUFLk 00:42:05](https://youtu.be/_wJJ9siUFLk?t=2525))
- Legend talent that never loses over stim from starting spelunking dungeons; he will buy it right after the video. (Pulse 2026-10-19, [DiimMepKdIs 00:24:39](https://youtu.be/DiimMepKdIs?t=1479))
- New white legend talent: 4x Mine Head currency gain and negative one depth charge, effectively three times for the entire upgrade. (Pulse 2026-10-19, [DiimMepKdIs 00:23:38](https://youtu.be/DiimMepKdIs?t=1418))
- Similar Jelly Operator legend talent gives plus one unlock, effectively 3x; pushed him to the diamond pickaxe. (Pulse 2026-10-19, [DiimMepKdIs 00:24:08](https://youtu.be/DiimMepKdIs?t=1448))
- Minehead legend talent gives 4x currency gains and the opponent gets minus one depth charge on 1/3/5 (minus three total); big progression surge. (Pulse 2026-10-18, [d5rlLej6x8U 00:13:44](https://youtu.be/d5rlLej6x8U?t=824))
- Daily operation talent is 2x and 4x at six points; plus one slot unlock on 1/3/5 (three extra slots) let him progress four or five obstructions. (Pulse 2026-10-18, [d5rlLej6x8U 00:14:15](https://youtu.be/d5rlLej6x8U?t=855))
- He wouldn't put these in high S tier because they cost 12 points and need the Lumi mechanic unlocked. (Pulse 2026-10-18, [d5rlLej6x8U 00:14:15](https://youtu.be/d5rlLej6x8U?t=855))
- Super duper talent tentatively A tier; worse than super talent point for point but still one of the best on the board. (Pulse 2026-09-25, [UrAwekQpjOE 00:01:02](https://youtu.be/UrAwekQpjOE?t=62))
- Shrine talent is A tier (maybe S) because shrines keep their exp when moved; he would still take super talent first. (Pulse 2026-09-25, [UrAwekQpjOE 00:02:03](https://youtu.be/UrAwekQpjOE?t=123))
- Obsolete No More is S tier because it is meta defining. (Pulse 2026-09-25, [UrAwekQpjOE 00:03:04](https://youtu.be/UrAwekQpjOE?t=184))
- Ribbon talent costs about seven points so hard to call S, but at minimum A tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:04:35](https://youtu.be/UrAwekQpjOE?t=275))
- Land rank fifth column talent is a three to six pointer; hard to place but it is A tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:05:35](https://youtu.be/UrAwekQpjOE?t=335))
- Compared with the other A tiers he places ribbons at A. (Pulse 2026-09-25, [UrAwekQpjOE 00:06:05](https://youtu.be/UrAwekQpjOE?t=365))
- Cog Lover is A tier (floating between B and A); very strong and necessary for its mechanic. (Pulse 2026-09-25, [UrAwekQpjOE 00:07:06](https://youtu.be/UrAwekQpjOE?t=426))
- Crook bubble talent is a solid B tier; 10 bubble levels per point is not a great return. (Pulse 2026-09-25, [UrAwekQpjOE 00:10:45](https://youtu.be/UrAwekQpjOE?t=645))
- Familiar Fireside is easily an S tier pickup even though the description doesn't make that clear. (Pulse 2026-09-25, [UrAwekQpjOE 00:12:51](https://youtu.be/UrAwekQpjOE?t=771))
- Daily Shopping Spree is straight S tier and necessary for progression; Royal Guardian is only really pushable with this. (Pulse 2026-09-25, [UrAwekQpjOE 00:14:23](https://youtu.be/UrAwekQpjOE?t=863))
- Crystal mob talent is still really good as a one pointer but now A tier; not prioritized over the S tiers. (Pulse 2026-09-25, [UrAwekQpjOE 00:16:25](https://youtu.be/UrAwekQpjOE?t=985))
- Drop rate talent is a high B tier because it is expensive in points, though good later when multiplied. (Pulse 2026-09-25, [UrAwekQpjOE 00:17:28](https://youtu.be/UrAwekQpjOE?t=1048))
- Gold food bonus talent is B tier: strong but not at the level of the A tiers. (Pulse 2026-09-25, [UrAwekQpjOE 00:19:29](https://youtu.be/UrAwekQpjOE?t=1169))
- Prisma/exalted stamp talent is S tier after debate; those mechanics are just so strong. (Pulse 2026-09-25, [UrAwekQpjOE 00:20:31](https://youtu.be/UrAwekQpjOE?t=1231))
- Coral Restoration is C tier; maybe it rises if future updates need coral. (Pulse 2026-09-25, [UrAwekQpjOE 00:22:04](https://youtu.be/UrAwekQpjOE?t=1324))
- Skillium Fancy is a point hog (seven points with research node) but high A tier, maybe low S. (Pulse 2026-09-25, [UrAwekQpjOE 00:22:38](https://youtu.be/UrAwekQpjOE?t=1358))
- Big Sig Fig is hard C tier: sigils aren't the most insane mechanic and it's a massive point hog. (Pulse 2026-09-25, [UrAwekQpjOE 00:24:09](https://youtu.be/UrAwekQpjOE?t=1449))
- Printer multi is not the strongest but not bad; the most B tier of B tiers. (Pulse 2026-09-25, [UrAwekQpjOE 00:25:13](https://youtu.be/UrAwekQpjOE?t=1513))
- Lab/divinity exp talent is solid B; if you need it your exping needs fixing since breakpoints were hit in world 5 and 6 without it. (Pulse 2026-09-25, [UrAwekQpjOE 00:26:14](https://youtu.be/UrAwekQpjOE?t=1574))
- Pure Bread Eggs is a niche within a niche but not bad; B tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:26:45](https://youtu.be/UrAwekQpjOE?t=1605))
- David Jones talent rated low originally but proved stronger than thought; sits in B tier, not amazing. (Pulse 2026-09-25, [UrAwekQpjOE 00:27:17](https://youtu.be/UrAwekQpjOE?t=1637))
- Villagers at the hole gain more exp: three pointer; high B tier since many other sources of villager exp. (Pulse 2026-09-25, [UrAwekQpjOE 00:27:49](https://youtu.be/UrAwekQpjOE?t=1669))
- Best Story Ever Told is middle of the pack A tier, not S for six points. (Pulse 2026-09-25, [UrAwekQpjOE 00:28:19](https://youtu.be/UrAwekQpjOE?t=1699))
- Exotic market talent is high A tier at minimum, borderline low S; not meta defining but really good. (Pulse 2026-09-25, [UrAwekQpjOE 00:28:49](https://youtu.be/UrAwekQpjOE?t=1729))
- Gold charm talent is niche for sneaking; C tier since lots of points for something just okay. (Pulse 2026-09-25, [UrAwekQpjOE 00:29:19](https://youtu.be/UrAwekQpjOE?t=1759))
- Blessing luck talent is C tier like gold charms: not useless but many points for something just okay. (Pulse 2026-09-25, [UrAwekQpjOE 00:29:50](https://youtu.be/UrAwekQpjOE?t=1790))
- Stamina regen talent is high B tier, doesn't squeak into A. (Pulse 2026-09-25, [UrAwekQpjOE 00:30:22](https://youtu.be/UrAwekQpjOE?t=1822))
- Fairy Friends Forever is a five pointer now high A tier since Orion and Poppy got buffs over time. (Pulse 2026-09-25, [UrAwekQpjOE 00:31:24](https://youtu.be/UrAwekQpjOE?t=1884))
- Cards are some of the biggest gains in the game; swapping cards gave over 50k drop rate; five pointer, S tier meta defining. (Pulse 2026-09-25, [UrAwekQpjOE 00:31:54](https://youtu.be/UrAwekQpjOE?t=1914))
- Picasso Gaming gets A tier, upgraded to A+ along with stamina regen after adding plus grades. (Pulse 2026-09-25, [UrAwekQpjOE 00:33:25](https://youtu.be/UrAwekQpjOE?t=2005))
- Slab bigger bonuses in world 5: low points needed, just okay, high B tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:33:57](https://youtu.be/UrAwekQpjOE?t=2037))
- Jar collectible talent is a five point 2x point hog but the two collectibles are good; B+. (Pulse 2026-09-25, [UrAwekQpjOE 00:35:30](https://youtu.be/UrAwekQpjOE?t=2130))
- Ballot talent has two ratings: S or D since it can be useless. (Pulse 2026-09-25, [UrAwekQpjOE 00:36:33](https://youtu.be/UrAwekQpjOE?t=2193))
- Revisiting: super talents get S+. (Pulse 2026-09-25, [UrAwekQpjOE 00:37:04](https://youtu.be/UrAwekQpjOE?t=2224))
- Shrines no matter where is straight A. (Pulse 2026-09-25, [UrAwekQpjOE 00:37:04](https://youtu.be/UrAwekQpjOE?t=2224))
- Obsolete No More is a one pointer for a meta defining upgrade so S+. (Pulse 2026-09-25, [UrAwekQpjOE 00:37:34](https://youtu.be/UrAwekQpjOE?t=2254))
- Statue and gold food drop talent is S+. (Pulse 2026-09-25, [UrAwekQpjOE 00:37:34](https://youtu.be/UrAwekQpjOE?t=2254))
- Ribbons every day is straight A despite many points. (Pulse 2026-09-25, [UrAwekQpjOE 00:37:34](https://youtu.be/UrAwekQpjOE?t=2254))
- Land rank talent gets A tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:38:07](https://youtu.be/UrAwekQpjOE?t=2287))
- Jeweled cogs straight A tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:38:38](https://youtu.be/UrAwekQpjOE?t=2318))
- Summoning familiar talent is straight S; ephemeral since useless after a point but more useful early. (Pulse 2026-09-25, [UrAwekQpjOE 00:38:38](https://youtu.be/UrAwekQpjOE?t=2318))
- Trimmed construction slot talent is straight A: very good at its niche but many points. (Pulse 2026-09-25, [UrAwekQpjOE 00:39:08](https://youtu.be/UrAwekQpjOE?t=2348))
- Guaranteed crystal mobs now A+; before the nerf it was probably S+, a full grade down. (Pulse 2026-09-25, [UrAwekQpjOE 00:39:40](https://youtu.be/UrAwekQpjOE?t=2380))
- Drop rate talent B+ since many points. (Pulse 2026-09-25, [UrAwekQpjOE 00:40:10](https://youtu.be/UrAwekQpjOE?t=2410))
- Extra kills talent is B. (Pulse 2026-09-25, [UrAwekQpjOE 00:40:10](https://youtu.be/UrAwekQpjOE?t=2410))
- Gold food bonus is B+: second best source outside pay to win. (Pulse 2026-09-25, [UrAwekQpjOE 00:40:10](https://youtu.be/UrAwekQpjOE?t=2410))
- Prisma and exalted talent finalized as S, on par with the familiar talent even at five points. (Pulse 2026-09-25, [UrAwekQpjOE 00:40:40](https://youtu.be/UrAwekQpjOE?t=2440))
- Daily coral C minus for now, could be good later. (Pulse 2026-09-25, [UrAwekQpjOE 00:41:11](https://youtu.be/UrAwekQpjOE?t=2471))
- Higher exp for all gains is on the edge of S so A+. (Pulse 2026-09-25, [UrAwekQpjOE 00:41:11](https://youtu.be/UrAwekQpjOE?t=2471))
- Sigils talent solid C. (Pulse 2026-09-25, [UrAwekQpjOE 00:41:11](https://youtu.be/UrAwekQpjOE?t=2471))
- Refinery cycles C+, could be B. (Pulse 2026-09-25, [UrAwekQpjOE 00:41:11](https://youtu.be/UrAwekQpjOE?t=2471))
- Printer output multi stays B, most B tier of B tiers. (Pulse 2026-09-25, [UrAwekQpjOE 00:41:44](https://youtu.be/UrAwekQpjOE?t=2504))
- Lab and divinity exp gets B+ due to early and late game usage and being a one pointer. (Pulse 2026-09-25, [UrAwekQpjOE 00:41:44](https://youtu.be/UrAwekQpjOE?t=2504))
- Both sneaking charm talents solid C. (Pulse 2026-09-25, [UrAwekQpjOE 00:42:15](https://youtu.be/UrAwekQpjOE?t=2535))
- Stamina regeneration for spelunking gets A minus though he still thinks B tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:42:15](https://youtu.be/UrAwekQpjOE?t=2535))
- Get all S tiers first since universally amazing then A tiers; after that is personal preference. S and A tier are pretty much must gets. (Pulse 2026-09-25, [UrAwekQpjOE 00:49:37](https://youtu.be/UrAwekQpjOE?t=2977))
- Prioritize one point talents since they give full value immediately; he now takes point cost into account. (Pulse 2026-09-25, [UrAwekQpjOE 00:50:07](https://youtu.be/UrAwekQpjOE?t=3007))
- Superb Gallerium is really bad: if you max gallery slots it gives nothing more, and its description is deceptive. (Pulse 2026-09-25, [UrAwekQpjOE 00:12:51](https://youtu.be/UrAwekQpjOE?t=771))
- Be sparing; keep maybe 5 or 10 points in reserve because a future patch or final row may give strong new content to buff immediately. (Pulse 2026-09-25, [UrAwekQpjOE 00:50:37](https://youtu.be/UrAwekQpjOE?t=3037))
- Players told to keep one point for the research update actually needed 12 and some 20 since nodes were in the corner; always keep more than you think. (Pulse 2026-09-25, [UrAwekQpjOE 00:51:38](https://youtu.be/UrAwekQpjOE?t=3098))
- Super talent points: +1 per milestone, spend on talents for extra levels. S tier, among the strongest, one of the first to pick. (Pulse 2026-09-25, [UrAwekQpjOE 00:00:00](https://youtu.be/UrAwekQpjOE?t=0))
- Recycled particle upgrades is easy D tier, maybe the worst on the board; if you log in you would just use atom clicks instead. (Pulse 2026-09-25, [UrAwekQpjOE 00:02:34](https://youtu.be/UrAwekQpjOE?t=154))
- Double Ain't Nothing is meta defining S tier: lets characters reach tens of millions of gold food drops and statues in the 7-800 range. (Pulse 2026-09-25, [UrAwekQpjOE 00:03:34](https://youtu.be/UrAwekQpjOE?t=214))
- Superb Gallerium is D tier; you could leave it at zero points. He only maxed it 3 days ago due to spare points. (Pulse 2026-09-25, [UrAwekQpjOE 00:13:53](https://youtu.be/UrAwekQpjOE?t=833))
- Inevitable Builder is A tier, one of the most debatable placements. (Pulse 2026-09-25, [UrAwekQpjOE 00:15:54](https://youtu.be/UrAwekQpjOE?t=954))
- Extra kills talent is solid B: useful for Death Note (eclipse skulls) but they were doing that easily without it. (Pulse 2026-09-25, [UrAwekQpjOE 00:18:29](https://youtu.be/UrAwekQpjOE?t=1109))
- Refinery cycle talent is high C tier: refinery stronger than sigils and fewer points but not as good as croc. (Pulse 2026-09-25, [UrAwekQpjOE 00:24:42](https://youtu.be/UrAwekQpjOE?t=1482))
- Meritocracy multiplier for the wing bonus is never useless; minimum S tier and might be S+. (Pulse 2026-09-25, [UrAwekQpjOE 00:36:33](https://youtu.be/UrAwekQpjOE?t=2193))
- Cattle croc bubbles upgraded to B+. (Pulse 2026-09-25, [UrAwekQpjOE 00:38:38](https://youtu.be/UrAwekQpjOE?t=2318))
- Daily shopping spree is meta defining so probably S+ (A+ said). (Pulse 2026-09-25, [UrAwekQpjOE 00:39:08](https://youtu.be/UrAwekQpjOE?t=2348))
- Davy Jones talent B+ (pointed out solid B) as three points. (Pulse 2026-09-25, [UrAwekQpjOE 00:42:15](https://youtu.be/UrAwekQpjOE?t=2535))
- A five node talent (likely cards) gets S+. (Pulse 2026-09-25, [UrAwekQpjOE 00:42:46](https://youtu.be/UrAwekQpjOE?t=2566))
- Not as critical as super talents since you can minmax by placing shrines in the town you need. (Pulse 2026-09-25, [UrAwekQpjOE 00:01:32](https://youtu.be/UrAwekQpjOE?t=92))
- Ribbon per day was B and is A today, a big increase. (Pulse 2026-09-25, [UrAwekQpjOE 00:43:49](https://youtu.be/UrAwekQpjOE?t=2629))
- Ribbon income still A minus: timegated and new mechanic needs over 20; not straight A. (Pulse 2026-09-25, [UrAwekQpjOE 00:44:21](https://youtu.be/UrAwekQpjOE?t=2661))
- Jeweled cogs per day was A and still A. (Pulse 2026-09-25, [UrAwekQpjOE 00:44:51](https://youtu.be/UrAwekQpjOE?t=2691))
- Yellow 10 cattle croc was B and is B. (Pulse 2026-09-25, [UrAwekQpjOE 00:44:51](https://youtu.be/UrAwekQpjOE?t=2691))
- Red two was C and today D; they didn't understand how it worked back then. (Pulse 2026-09-25, [UrAwekQpjOE 00:44:51](https://youtu.be/UrAwekQpjOE?t=2691))
- Red three previously S, S+ today. (Pulse 2026-09-25, [UrAwekQpjOE 00:44:51](https://youtu.be/UrAwekQpjOE?t=2691))
- Red four was A and A today; same for red five. (Pulse 2026-09-25, [UrAwekQpjOE 00:45:24](https://youtu.be/UrAwekQpjOE?t=2724))
- Red six drop rate was B+ and is bumped to A minus; a lot of points to spend. (Pulse 2026-09-25, [UrAwekQpjOE 00:45:24](https://youtu.be/UrAwekQpjOE?t=2724))
- Red seven was C, today B. (Pulse 2026-09-25, [UrAwekQpjOE 00:45:55](https://youtu.be/UrAwekQpjOE?t=2755))
- Golden food multi was B and is B today. (Pulse 2026-09-25, [UrAwekQpjOE 00:45:55](https://youtu.be/UrAwekQpjOE?t=2755))
- Red nine prisma was S and S today. (Pulse 2026-09-25, [UrAwekQpjOE 00:45:55](https://youtu.be/UrAwekQpjOE?t=2755))
- Daily coral was C and is C. (Pulse 2026-09-25, [UrAwekQpjOE 00:46:27](https://youtu.be/UrAwekQpjOE?t=2787))
- Brown one was S and gets A+ today; could be S minus. (Pulse 2026-09-25, [UrAwekQpjOE 00:46:27](https://youtu.be/UrAwekQpjOE?t=2787))
- Brown two sigil speed was C and is C. (Pulse 2026-09-25, [UrAwekQpjOE 00:46:27](https://youtu.be/UrAwekQpjOE?t=2787))
- Brown three was B and went down to C+. (Pulse 2026-09-25, [UrAwekQpjOE 00:46:27](https://youtu.be/UrAwekQpjOE?t=2787))
- Brown four printer was C and is B today; could drop to B minus. (Pulse 2026-09-25, [UrAwekQpjOE 00:46:58](https://youtu.be/UrAwekQpjOE?t=2818))
- Lab exp gain was B and still B. (Pulse 2026-09-25, [UrAwekQpjOE 00:46:58](https://youtu.be/UrAwekQpjOE?t=2818))
- Breeding egg rank up chance was C and is B. (Pulse 2026-09-25, [UrAwekQpjOE 00:46:58](https://youtu.be/UrAwekQpjOE?t=2818))
- David Jones was C and went up to B; could be B minus. (Pulse 2026-09-25, [UrAwekQpjOE 00:47:30](https://youtu.be/UrAwekQpjOE?t=2850))
- Hole and hole villager exp were C and are B; he was kinder today. (Pulse 2026-09-25, [UrAwekQpjOE 00:47:30](https://youtu.be/UrAwekQpjOE?t=2850))
- Monument rewards were S and A+ today. (Pulse 2026-09-25, [UrAwekQpjOE 00:47:30](https://youtu.be/UrAwekQpjOE?t=2850))
- Exotic market purchases were S and A+ today. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:00](https://youtu.be/UrAwekQpjOE?t=2880))
- Sneaking charms and blessing luck were C and are C. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:00](https://youtu.be/UrAwekQpjOE?t=2880))
- Green four Orion and Poppy was A and A. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:00](https://youtu.be/UrAwekQpjOE?t=2880))
- Green five equipped cards was S and S. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:34](https://youtu.be/UrAwekQpjOE?t=2914))
- Gaming pallet was S and A+ today. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:34](https://youtu.be/UrAwekQpjOE?t=2914))
- Slab and jar collectibles were C and B+ today. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:34](https://youtu.be/UrAwekQpjOE?t=2914))
- Green X meritocracy was S and S. (Pulse 2026-09-25, [UrAwekQpjOE 00:49:07](https://youtu.be/UrAwekQpjOE?t=2947))
- Little changed overall; crystal spawn nerf was the biggest move (a full tier); red two learned to be useless. (Pulse 2026-09-25, [UrAwekQpjOE 00:49:07](https://youtu.be/UrAwekQpjOE?t=2947))
- Recycled particle (unspent) gets D minus. (Pulse 2026-09-25, [UrAwekQpjOE 00:37:34](https://youtu.be/UrAwekQpjOE?t=2254))
- Gallerium gets straight D. (Pulse 2026-09-25, [UrAwekQpjOE 00:39:08](https://youtu.be/UrAwekQpjOE?t=2348))
- Crook is good early game and terrible mid game; best at pushing Bob in endgame. Early to mid game players lack other sources unless stamp hits. (Pulse 2026-09-25, [UrAwekQpjOE 00:10:12](https://youtu.be/UrAwekQpjOE?t=612))
- Inevitable Builder is very good for construction but with diminishing returns; not worth five points compared with Daily Shopping Spree; better than cattle croc. (Pulse 2026-09-25, [UrAwekQpjOE 00:15:23](https://youtu.be/UrAwekQpjOE?t=923))
- Yummy Pea Shrink? in cooking gives him 92,000% gold food; the legend talent source gives 15,500%. Top three sources excluding pay to win. (Pulse 2026-09-25, [UrAwekQpjOE 00:18:59](https://youtu.be/UrAwekQpjOE?t=1139))
- Prisma and exalted talent is expensive (3% per point) and comparable to the S tier familiar talent; five pointer versus two pointer. (Pulse 2026-09-25, [UrAwekQpjOE 00:20:00](https://youtu.be/UrAwekQpjOE?t=1200))
- Sigils give some good things (true damage multi with research nodes liquid rates sigil-on-sigil refinery base stats) but extra crystals got nerfed; lots of trash. (Pulse 2026-09-25, [UrAwekQpjOE 00:23:38](https://youtu.be/UrAwekQpjOE?t=1418))
- Gaming palette talent is a five pointer; strong, scales decently, not as strong as cards, min A tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:32:54](https://youtu.be/UrAwekQpjOE?t=1974))
- Yellow one was S previously and agrees today. (Pulse 2026-09-25, [UrAwekQpjOE 00:43:18](https://youtu.be/UrAwekQpjOE?t=2598))
- Yellow three previously A, now S as a one pointer; agrees with last year's Paul on needing to go back up. (Pulse 2026-09-25, [UrAwekQpjOE 00:43:18](https://youtu.be/UrAwekQpjOE?t=2598))
- Unspent/recycled previously D and still D. (Pulse 2026-09-25, [UrAwekQpjOE 00:43:49](https://youtu.be/UrAwekQpjOE?t=2629))
- Yellow five and six were S previously and S today. (Pulse 2026-09-25, [UrAwekQpjOE 00:43:49](https://youtu.be/UrAwekQpjOE?t=2629))
- Red one previously S and S today. (Pulse 2026-09-25, [UrAwekQpjOE 00:44:51](https://youtu.be/UrAwekQpjOE?t=2691))
- Green three stamina regen was B and A minus today (also B). (Pulse 2026-09-25, [UrAwekQpjOE 00:48:00](https://youtu.be/UrAwekQpjOE?t=2880))
- Ballot bonus was B with a caveat that it could be D or S. (Pulse 2026-09-25, [UrAwekQpjOE 00:48:34](https://youtu.be/UrAwekQpjOE?t=2914))
- Pulse is making a legend talent tier list as he goes; it may be difficult (Pulse 2026-09-25, [UrAwekQpjOE 00:00:00](https://youtu.be/UrAwekQpjOE?t=0))
- Guaranteed crystal mob talent got nerfed from 21x to 4x; now 364 daily guaranteed; previously clear S tier. (Pulse 2026-09-25, [UrAwekQpjOE 00:15:54](https://youtu.be/UrAwekQpjOE?t=954))
- Super talent points let him push already strong talents into super talents; he gets an extra 125 levels from this. (Pulse 2026-09-25, [UrAwekQpjOE 00:00:30](https://youtu.be/UrAwekQpjOE?t=30))
- Super duper talent buffs the previous talent for 10 extra levels per point, costs more per point. (Pulse 2026-09-25, [UrAwekQpjOE 00:01:02](https://youtu.be/UrAwekQpjOE?t=62))
- Shrine World Order Bill makes shrines gain exp from exp gains no matter which world you are in; very good. (Pulse 2026-09-25, [UrAwekQpjOE 00:01:02](https://youtu.be/UrAwekQpjOE?t=62))
- Recycled particle upgrades spends 100% of alternate particle upgrades daily evenly across the first bubbles of each color for free, but requires logging in. (Pulse 2026-09-25, [UrAwekQpjOE 00:02:03](https://youtu.be/UrAwekQpjOE?t=123))
- Obsolete No More: the Equinox Valley metal detector bonus no longer resets when you find a new best nugget; meta for pushing deeper into nugget. (Pulse 2026-09-25, [UrAwekQpjOE 00:03:04](https://youtu.be/UrAwekQpjOE?t=184))
- Blue Ribbon Certification gives plus ribbons every day for the cooking ribbon shelf; ribbons are insanely timegated with few other sources for free to play. (Pulse 2026-09-25, [UrAwekQpjOE 00:04:04](https://youtu.be/UrAwekQpjOE?t=244))
- Extended database talent gives 60 max level for the fifth column of farming land ranks; very good because world 6 database nodes are good. (Pulse 2026-09-25, [UrAwekQpjOE 00:04:35](https://youtu.be/UrAwekQpjOE?t=275))
- Cog Lover claims more jeweled cogs every day if unlocked; jeweled cogs are meta for construction with a big gulf over purple cogs. (Pulse 2026-09-25, [UrAwekQpjOE 00:06:35](https://youtu.be/UrAwekQpjOE?t=395))
- Crook Bubblin gives extra bubble levels per day for each of Cancer Crook's bubbles; endgame Crook is straight RNG. (Pulse 2026-09-25, [UrAwekQpjOE 00:07:06](https://youtu.be/UrAwekQpjOE?t=426))
- Other sources of extra bubble levels exist like zenith market; only the crook stamp progresses past that and it dwarfs everything else but can't be targeted. (Pulse 2026-09-25, [UrAwekQpjOE 00:07:37](https://youtu.be/UrAwekQpjOE?t=457))
- Familiar Fireside: 80% chance buying a summoning familiar does not raise the cost; deceptive wording. (Pulse 2026-09-25, [UrAwekQpjOE 00:11:16](https://youtu.be/UrAwekQpjOE?t=676))
- The free chance doesn't consume attempts, so you get extra clicks and extra familiars; level stays the same and you keep clicking. (Pulse 2026-09-25, [UrAwekQpjOE 00:11:47](https://youtu.be/UrAwekQpjOE?t=707))
- Daily Shopping Spree: the first 48 masterclass upgrades bought each day are 80% cheaper. (Pulse 2026-09-25, [UrAwekQpjOE 00:14:23](https://youtu.be/UrAwekQpjOE?t=863))
- Inevitable Builder adds one trimmed (golden) construction slot and makes them multiplier faster; he gets 64x. (Pulse 2026-09-25, [UrAwekQpjOE 00:14:53](https://youtu.be/UrAwekQpjOE?t=893))
- Talent gives 3,500% drop rate to all players at 500 per level; many points; good for world 7 players with single to double digit drop rate. (Pulse 2026-09-25, [UrAwekQpjOE 00:16:57](https://youtu.be/UrAwekQpjOE?t=1017))
- Prisma bubbles and exalted stamps bonus is 15% higher; both are among the strongest mechanics in the game. (Pulse 2026-09-25, [UrAwekQpjOE 00:19:29](https://youtu.be/UrAwekQpjOE?t=1169))
- Yet another printer multi: printer output multiplier each day for 20 days, resets when taking a new sample. (Pulse 2026-09-25, [UrAwekQpjOE 00:25:13](https://youtu.be/UrAwekQpjOE?t=1513))
- Higher exp gain for laboratory and divinity (exp only not points); stacks with other exp sources; lab opal jewels are given free at break points. (Pulse 2026-09-25, [UrAwekQpjOE 00:25:43](https://youtu.be/UrAwekQpjOE?t=1543))
- Best Story Ever Told: 4x higher reward multi for all monument stories in World 5 cabins plus reward multi build up for an extra 300 hours. (Pulse 2026-09-25, [UrAwekQpjOE 00:28:19](https://youtu.be/UrAwekQpjOE?t=1699))
- Gets 6x more levels when buying exotic market upgrades; one of the very few ways to increase exotic market, which is strong. (Pulse 2026-09-25, [UrAwekQpjOE 00:28:49](https://youtu.be/UrAwekQpjOE?t=1729))
- The Charms Got Rid: all gold charms give 2.25x higher bonuses; he levelled it a few days ago. (Pulse 2026-09-25, [UrAwekQpjOE 00:29:19](https://youtu.be/UrAwekQpjOE?t=1759))
- 6x better luck when using blessings in the sneaking inventory. (Pulse 2026-09-25, [UrAwekQpjOE 00:29:50](https://youtu.be/UrAwekQpjOE?t=1790))
- Lightning Fast Naps gives faster stamina regeneration for spelunking; 2.25x multiplier for five points; even as spelunking main he struggles to put points in. (Pulse 2026-09-25, [UrAwekQpjOE 00:30:22](https://youtu.be/UrAwekQpjOE?t=1822))
- Rose emerald gives faster villager study rate; his study rate is 1.4 million, mostly rose emerald; negative opals happened for unknown reason. (Pulse 2026-09-25, [UrAwekQpjOE 00:34:29](https://youtu.be/UrAwekQpjOE?t=2069))
- Democracy for the Win gives higher bonuses for the winning bonus of the week; strong if divinity week, useless if voted additive exp. (Pulse 2026-09-25, [UrAwekQpjOE 00:36:01](https://youtu.be/UrAwekQpjOE?t=2161))
- Double Ain't Nothing: statue and gold food drops come in bundles of 8x instead of 2x; level three base and six with research node. (Pulse 2026-09-25, [UrAwekQpjOE 00:03:34](https://youtu.be/UrAwekQpjOE?t=214))
- Fifth land rank column: huge stealth per farming level, a big drop rate increase (3000 flat), extra total damage and all stat bonus. Pretty strong. (Pulse 2026-09-25, [UrAwekQpjOE 00:05:05](https://youtu.be/UrAwekQpjOE?t=305))
- Familiar Fireside gave him hundreds of extra clicks; theoretically 5x the familiars per 3 days, massively accelerates summoning. (Pulse 2026-09-25, [UrAwekQpjOE 00:12:20](https://youtu.be/UrAwekQpjOE?t=740))
- Superb Gallerium raises the base amount of gallery slots by +1 rather than grade by +1; only up to about tier two, no tier three. (Pulse 2026-09-25, [UrAwekQpjOE 00:13:22](https://youtu.be/UrAwekQpjOE?t=802))
- Thanatos? Teaching gives 1000 extra kills for opening portals and Death Note; additive not a multiplier. (Pulse 2026-09-25, [UrAwekQpjOE 00:17:59](https://youtu.be/UrAwekQpjOE?t=1079))
- Gold food bonus talent is additive not a multiplier, yet is a top three source of gold food bonus; biggest sources are from cooking. (Pulse 2026-09-25, [UrAwekQpjOE 00:18:29](https://youtu.be/UrAwekQpjOE?t=1109))
- Coral Restoration gives more daily coral; coral is strong: gallery 30% bonuses amazing, brain coral trash, anemone coral adds a bonus, ninja knowledge is niche. (Pulse 2026-09-25, [UrAwekQpjOE 00:21:02](https://youtu.be/UrAwekQpjOE?t=1262))
- Skillium Fancy multiplies exp gain for all skills except research and the W7 skill three (including spelunking); hard multiplier. (Pulse 2026-09-25, [UrAwekQpjOE 00:22:04](https://youtu.be/UrAwekQpjOE?t=1324))
- Big Sig Fig makes sigils and alchemy level up 10x faster; niche; he has two sigils left (eclectic tier) and it helps. (Pulse 2026-09-25, [UrAwekQpjOE 00:23:08](https://youtu.be/UrAwekQpjOE?t=1388))
- Refinery cycles are X faster; strong for its niche but not needed. (Pulse 2026-09-25, [UrAwekQpjOE 00:24:09](https://youtu.be/UrAwekQpjOE?t=1449))
- Pure Bread Eggs raises the chance for breeding eggs to rank up (10x higher than normal); niche, one pointer. (Pulse 2026-09-25, [UrAwekQpjOE 00:26:45](https://youtu.be/UrAwekQpjOE?t=1605))
- David Jones Returns gives bonus to the same stats as David Jones training (World 5 gem shop) and also reduces minimum travel time. (Pulse 2026-09-25, [UrAwekQpjOE 00:27:17](https://youtu.be/UrAwekQpjOE?t=1637))
- Fairy Friends Forever makes bonuses from friends Orion and Poppy 11x bigger; he gets 5000% drop rate from Orion alone and 1.3k AFK gains. (Pulse 2026-09-25, [UrAwekQpjOE 00:31:24](https://youtu.be/UrAwekQpjOE?t=1884))
- Actively equipped cards give 1.75x higher bonuses and stack lab chips; his drop rate is 355,000. (Pulse 2026-09-25, [UrAwekQpjOE 00:31:54](https://youtu.be/UrAwekQpjOE?t=1914))
- Picasso Gaming makes all bonuses from gaming palette colors 2.25x higher; palette has many good things like mossy green (cell damage) and prisma bonus. (Pulse 2026-09-25, [UrAwekQpjOE 00:32:24](https://youtu.be/UrAwekQpjOE?t=1944))
- Higher bonuses from jar collectibles in cavern 11; two key jar collectibles to push: rose emerald and a mint? gem. (Pulse 2026-09-25, [UrAwekQpjOE 00:33:57](https://youtu.be/UrAwekQpjOE?t=2037))
- He compares today's tier list to his earlier guide from a year ago. (Pulse 2026-09-25, [UrAwekQpjOE 00:42:46](https://youtu.be/UrAwekQpjOE?t=2566))
- Legend talent red three gives 48 upgrades a day for masterclass and makes masterclasses 80% cheaper; get it rolling before merit week. (Pulse 2026-09-09, [qJbJAPXIlTo 00:08:18](https://youtu.be/qJbJAPXIlTo?t=498))
- Before merit starts: prep legend talent red three for 80% cost reduction. (Pulse 2026-09-09, [0XY_KZpRW6s 00:01:02](https://youtu.be/0XY_KZpRW6s?t=62))
- Legendary yellow fever raises max level of certain yellow talent points by +3 and gives class XP multiplier. (Pulse 2026-09-02, [oRTdKQdYJv0 00:25:01](https://youtu.be/oRTdKQdYJv0?t=1501))
- The free-charge behavior may be fixed; finish Royal Guardian upgrades before spending shopping charges on other master classes. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:15:35](https://youtu.be/IbKDBxBJRzQ?t=935))
- Daily Shopping Spree provides eighty-percent reduction, and Royal Guardian currently receives it without consuming charges. (Griffy 2026-08-29, [IbKDBxBJRzQ 00:15:22](https://youtu.be/IbKDBxBJRzQ?t=922))
- Fixed 80% MC cost reduction for first few upgrades (Wall of Mirrors legend talent) not applying for RG; max level gives about 48 reductions, probably not reachable. (Pulse 2026-08-29, [oEq-mndoO64 00:06:10](https://youtu.be/oEq-mndoO64?t=370))
- This tech stops working if you spend on other master classes. (Pulse 2026-08-27, [SJ81rSi7UTk 00:01:31](https://youtu.be/SJ81rSi7UTk?t=91))
- Legends talent master class reduction works infinitely on Royal Guardian without consuming attempts giving 100% uptime on the 80% reduction. (Pulse 2026-08-27, [SJ81rSi7UTk 00:01:31](https://youtu.be/SJ81rSi7UTk?t=91))
- "6:00 Crystal" (garbled) legend talent reduced from 21x to 4x; he calls it a huge insane nerf. (Pulse 2026-08-26, [COdTo4Ulrsc 00:08:39](https://youtu.be/COdTo4Ulrsc?t=519))
- The most important legend talents are statue and golden-food duplication. (Griffy 2026-07-29, [_maMoJLg6YE 01:25:46](https://youtu.be/_maMoJLg6YE?t=5146))
- In World 7 character level thresholds award legend points for strong bonuses. (Griffy 2026-07-19, [8C9vFwK6bUg 00:13:14](https://youtu.be/8C9vFwK6bUg?t=794))
- Walamus provides ten-times class XP and ten legend talent points. (Griffy 2026-07-19, [8C9vFwK6bUg 00:13:14](https://youtu.be/8C9vFwK6bUg?t=794))
- Obsolete No More is strong alongside Metal Detector. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:00:44](https://youtu.be/kD7KZ5zX6Ss?t=3644))
- Acquire the extra-kill talent for portals and Death Note while multikill remains limited. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:14](https://youtu.be/kD7KZ5zX6Ss?t=3674))
- Invest in refinery-cycle bonuses while salt locked. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:44](https://youtu.be/kD7KZ5zX6Ss?t=3704))
- Purebred Eggs becomes useful when pushing breeding. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:44](https://youtu.be/kD7KZ5zX6Ss?t=3704))
- Davy Jones helps later sailing progression. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:44](https://youtu.be/kD7KZ5zX6Ss?t=3704))
- The talent increasing actively equipped card bonuses is very strong. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:02:14](https://youtu.be/kD7KZ5zX6Ss?t=3734))
- The ballot multiplier talent is a good choice. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:02:14](https://youtu.be/kD7KZ5zX6Ss?t=3734))
- Extended Database is unnecessary before Land Ranks unlock. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:00:44](https://youtu.be/kD7KZ5zX6Ss?t=3644))
- At least one point in the jeweled-cog talent would help. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:14](https://youtu.be/kD7KZ5zX6Ss?t=3674))
- The summoning-related talent is exceptionally strong. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:14](https://youtu.be/kD7KZ5zX6Ss?t=3674))
- The experience talent benefiting skills except World Seven research is worthwhile. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:44](https://youtu.be/kD7KZ5zX6Ss?t=3704))
- Do not prioritize sigil-related talent investment yet. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:44](https://youtu.be/kD7KZ5zX6Ss?t=3704))
- Delay Exotic Market and gold-charm and faster-regeneration talents for now. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:44](https://youtu.be/kD7KZ5zX6Ss?t=3704))
- Opal Style may be useful for villager experience. (Griffy 2026-04-23, [kD7KZ5zX6Ss 01:01:44](https://youtu.be/kD7KZ5zX6Ss?t=3704))
- Combine Metal Detector with the no-reset nugget talent to keep improving nugget progression. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:21:57](https://youtu.be/kD7KZ5zX6Ss?t=1317))
- The new Bubba companion and legend talents make Orion and Poppy progression bonuses more valuable. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:12:50](https://youtu.be/Ks4F_wrmVRA?t=770))
- The observed issue is ignored super talent scaling rather than a drop rate cap. (Griffy 2026-01-29, [dliS5ZjijlA 03:07:30](https://youtu.be/dliS5ZjijlA?t=11250))
- The kills per kill legendary talent cannot help before reaching world seven. (Griffy 2026-01-29, [dliS5ZjijlA 01:43:06](https://youtu.be/dliS5ZjijlA?t=6186))
- Several super talents reportedly give no benefit despite the creator remembering earlier successful tests. (Griffy 2026-01-29, [dliS5ZjijlA 03:08:11](https://youtu.be/dliS5ZjijlA?t=11291))
- World seven legendary points provide a lab XP multiplier unavailable to earlier players. (Griffy 2026-01-29, [Rr5KiEflTWE 00:05:05](https://youtu.be/Rr5KiEflTWE?t=305))
- Chat reports account wide page five talents receive no additional benefit when supered. (Griffy 2026-01-29, [dliS5ZjijlA 02:48:08](https://youtu.be/dliS5ZjijlA?t=10088))
### 2025
- Recommendations are opinion based and many talents have diminishing returns. (Griffy 2025-11-28, [fo2WwEKsty0 00:01:32](https://youtu.be/fo2WwEKsty0?t=92))
- Super talents add bonus levels to selected talents. (Griffy 2025-11-28, [fo2WwEKsty0 00:00:00](https://youtu.be/fo2WwEKsty0?t=0))
- The yellow super talent unlock grants points based on each character's level. (Griffy 2025-11-28, [fo2WwEKsty0 00:00:31](https://youtu.be/fo2WwEKsty0?t=31))
- Super Duper increases the baseline super talent level bonus. (Griffy 2025-11-28, [fo2WwEKsty0 00:00:31](https://youtu.be/fo2WwEKsty0?t=31))
- Yellow 1 gives +1 super talent point after level 500; he says it is 100% suggested. (Griffy 2025-11-10, [GIs09k2bhkY 00:01:00](https://youtu.be/GIs09k2bhkY?t=60))
- Super talent points let you get tentacle eye to 5 seconds which he calls busted; yellow 1 is a must-have. (Griffy 2025-11-10, [GIs09k2bhkY 00:01:31](https://youtu.be/GIs09k2bhkY?t=91))
- Yellow 2 super duper talent stacks on super talents giving +100 instead of +50; works in synergy and is an absolute must. (Griffy 2025-11-10, [GIs09k2bhkY 00:01:31](https://youtu.be/GIs09k2bhkY?t=91))
- Yellow 3 gives shrine XP and AFK gains in any world regardless of placement; costs one point; he suggests it. (Griffy 2025-11-10, [GIs09k2bhkY 00:02:02](https://youtu.be/GIs09k2bhkY?t=122))
- Yellow 6 makes arcane cultist double-food drops come in bundles of five at full upgrade; massive free food and an absolute must. (Griffy 2025-11-10, [GIs09k2bhkY 00:03:35](https://youtu.be/GIs09k2bhkY?t=215))
- Get every bonus to reach a 100% chance for times-two food and statue drops; arcane cultist is the best way. (Griffy 2025-11-10, [GIs09k2bhkY 00:03:35](https://youtu.be/GIs09k2bhkY?t=215))
- Yellow 8 extended database gives +30 max level to the fifth column of the farming land rank database; strong for damage and drop rate and a must despite costing three. (Griffy 2025-11-10, [GIs09k2bhkY 00:04:39](https://youtu.be/GIs09k2bhkY?t=279))
- Yellow 9 cog lover gives up to +5 jeweled cogs per day that exceed the 65% booster cog cap; strongly suggested to juice the cog board. (Griffy 2025-11-10, [GIs09k2bhkY 00:05:09](https://youtu.be/GIs09k2bhkY?t=309))
- Red 4 inevitable builder adds an extra gold construction slot (2.5x faster); a must for crafting new shrines for coral percent and spelunking power/XP. (Griffy 2025-11-10, [GIs09k2bhkY 00:08:44](https://youtu.be/GIs09k2bhkY?t=524))
- Red 9 Wawa makes prisma bubble and exalted bonuses 15% higher; a must but buy later since it costs five. (Griffy 2025-11-10, [GIs09k2bhkY 00:11:51](https://youtu.be/GIs09k2bhkY?t=711))
- Red 10 coral restoration gives 60% more coral gained daily; one of the most time-gated mechanics in World 7 coral reef. (Griffy 2025-11-10, [GIs09k2bhkY 00:12:52](https://youtu.be/GIs09k2bhkY?t=772))
- Coral reef upgrades only give about 7%/5%/3% so a 60% increase is an absolute must with no questions. (Griffy 2025-11-10, [GIs09k2bhkY 00:13:23](https://youtu.be/GIs09k2bhkY?t=803))
- Brown 1 skillium fancies gives 4x XP for all skills including spelunking; an obvious yes. (Griffy 2025-11-10, [GIs09k2bhkY 00:13:23](https://youtu.be/GIs09k2bhkY?t=803))
- Brown 9 raises monument statue rewards multi in W5 caverns (+150 hours); get it if lazy about bravery/justice/wisdom daily; 100% get. (Griffy 2025-11-10, [GIs09k2bhkY 00:17:27](https://youtu.be/GIs09k2bhkY?t=1047))
- Green 3 gives 1.5x spelunking stamina regeneration; stamina is very slow so he says it is a must. (Griffy 2025-11-10, [GIs09k2bhkY 00:20:33](https://youtu.be/GIs09k2bhkY?t=1233))
- Overcap stamina fills a bar boosting amber gain up to about 2x; fill everyone's stamina before bed then do a big amber run in the morning. (Griffy 2025-11-10, [GIs09k2bhkY 00:21:05](https://youtu.be/GIs09k2bhkY?t=1265))
- Green 5 gives 1.75x bonus on equipped cards and stacks with the lab chip doubling a card; 100% yes. (Griffy 2025-11-10, [GIs09k2bhkY 00:22:05](https://youtu.be/GIs09k2bhkY?t=1325))
- Green 6 doubles all gaming palette color bonuses (prisma exalted stamps skill efficiency growth speed double statue and gold food); a yes. (Griffy 2025-11-10, [GIs09k2bhkY 00:22:36](https://youtu.be/GIs09k2bhkY?t=1356))
- Red 3 makes first 24 maxed upgrades per buy 80% cheaper for masterclasses; a must if masterclasses are established otherwise wait. (Griffy 2025-11-10, [GIs09k2bhkY 00:07:43](https://youtu.be/GIs09k2bhkY?t=463))
- Interact with the Walamus in World 7 town to invest legendary points. (Griffy 2025-11-10, [GIs09k2bhkY 00:00:30](https://youtu.be/GIs09k2bhkY?t=30))
- Red 5 now gives at most 777 crystals for one point vs about 21-31 before; after the nerf he suggests it for the daily crystal farm. (Griffy 2025-11-10, [GIs09k2bhkY 00:09:16](https://youtu.be/GIs09k2bhkY?t=556))
- Brown 8 gives hole villagers 4x XP; good for early push to 15 for dragon statues and later for study rate and conjuror points; he suggests it. (Griffy 2025-11-10, [GIs09k2bhkY 00:16:57](https://youtu.be/GIs09k2bhkY?t=1017))
- Red 3 helps push great tome (deathbringer) aluminum atom (wind walker) and arcane cultist upgrades; spend them every day in later game. (Griffy 2025-11-10, [GIs09k2bhkY 00:08:13](https://youtu.be/GIs09k2bhkY?t=493))
- Yellow 10 levels the strength agility and wisdom bubbles daily via Kru; free levels but situational as it is too early to call. (Griffy 2025-11-10, [GIs09k2bhkY 00:05:40](https://youtu.be/GIs09k2bhkY?t=340))
- Red 1 familiar fire sale gives a chance to not use a familiar charge (25 levels vs 10); strong for summoning XP but situational. (Griffy 2025-11-10, [GIs09k2bhkY 00:06:10](https://youtu.be/GIs09k2bhkY?t=370))
- Red 2 superb gallerium raises grade on four galleries (trophy side); situational and costs two points. (Griffy 2025-11-10, [GIs09k2bhkY 00:07:13](https://youtu.be/GIs09k2bhkY?t=433))
- Red 6 greatest drop party costs four points for 20x (2000%) drop rate; situational but get it eventually if you have spare points. (Griffy 2025-11-10, [GIs09k2bhkY 00:09:49](https://youtu.be/GIs09k2bhkY?t=589))
- Brown 2 levels alchemy sigils faster; not now since a new spelunking sigil tier is coming; situational pending that. (Griffy 2025-11-10, [GIs09k2bhkY 00:13:54](https://youtu.be/GIs09k2bhkY?t=834))
- Brown 5 gives 4x XP to laboratory and divinity; maybe if you have not done the grind or want a high-level bear; otherwise no. (Griffy 2025-11-10, [GIs09k2bhkY 00:15:24](https://youtu.be/GIs09k2bhkY?t=924))
- Green 7 gives a slightly bigger World 5 slab bonus (max ~1.3x); slab bonuses are weak so situational at best. (Griffy 2025-11-10, [GIs09k2bhkY 00:23:06](https://youtu.be/GIs09k2bhkY?t=1386))
- Green 9 gives +25% of the weekly ballot winning bonus; situational as players often pick wrong bonuses like class XP. (Griffy 2025-11-10, [GIs09k2bhkY 00:24:06](https://youtu.be/GIs09k2bhkY?t=1446))
- Brown 4 printer multi gives printer output for 20 days; we have plenty of printer stuff so avoid completely. (Griffy 2025-11-10, [GIs09k2bhkY 00:14:54](https://youtu.be/GIs09k2bhkY?t=894))
- Brown 6 purebred eggs gives 10x breeding rank for egg rarity not pet power; he misread it when buying and says no. (Griffy 2025-11-10, [GIs09k2bhkY 00:15:24](https://youtu.be/GIs09k2bhkY?t=924))
- Yellow 4 spends all unspent alternative particles; unsure if it needs login; he would not suggest it and says to keep spending particles yourself. (Griffy 2025-11-10, [GIs09k2bhkY 00:02:02](https://youtu.be/GIs09k2bhkY?t=122))
- Future videos planned: an introduction to spelunking and an introduction to super talents. (Griffy 2025-11-10, [GIs09k2bhkY 00:26:10](https://youtu.be/GIs09k2bhkY?t=1570))
- Yellow 7 raises ribbon rarity chance; endgamers and whales should grab it but it is situational and can be skipped if your deathbringer is weak. (Griffy 2025-11-10, [GIs09k2bhkY 00:04:07](https://youtu.be/GIs09k2bhkY?t=247))
- Red 7 gives up to 400% more Death Note kills and portal activations per kill; mid because World 7 nerf is about 90% and dynamic. (Griffy 2025-11-10, [GIs09k2bhkY 00:10:20](https://youtu.be/GIs09k2bhkY?t=620))
- Red 8 gold food bonus is additive not multiplicative; situational and not now. (Griffy 2025-11-10, [GIs09k2bhkY 00:11:20](https://youtu.be/GIs09k2bhkY?t=680))
- Brown 10 gives more levels on exotic market upgrades; too early to know the value so situational. (Griffy 2025-11-10, [GIs09k2bhkY 00:18:29](https://youtu.be/GIs09k2bhkY?t=1109))
- Green 2 gives 3x luck from blessings in sneaking inventory; symbols from green coral upgrade slots; situational as sneaking progress is stalling. (Griffy 2025-11-10, [GIs09k2bhkY 00:20:03](https://youtu.be/GIs09k2bhkY?t=1203))
- Green 8 raises jar collectible bonus in cavern 11; okay for study rate if missing collectibles or at 0% chance; otherwise better options. (Griffy 2025-11-10, [GIs09k2bhkY 00:23:36](https://youtu.be/GIs09k2bhkY?t=1416))
- Green 10 gives 20% higher multiplier on multi-mediocracy winning bonus; needs demon blob material to vote; valuable but situational on community picks. (Griffy 2025-11-10, [GIs09k2bhkY 00:24:37](https://youtu.be/GIs09k2bhkY?t=1477))
- Brown 7 Davy Jones return gives same stats as gem shop item and cuts minimum travel time; not suggested as sailing is hourly checked anyway (~56-58 min). (Griffy 2025-11-10, [GIs09k2bhkY 00:16:27](https://youtu.be/GIs09k2bhkY?t=987))
- Recent change today: Lava capped crystal spawn chance at about one in 100; extra chance only boosts XP because infinite crystals were lagging games. (Griffy 2025-11-10, [GIs09k2bhkY 00:09:16](https://youtu.be/GIs09k2bhkY?t=556))
- Legendary points come from the gem shop and clam work and from levelling characters. (Griffy 2025-11-10, [GIs09k2bhkY 00:00:30](https://youtu.be/GIs09k2bhkY?t=30))
- You get one legendary point per 100 character levels after level 500; he knows no other sources. (Griffy 2025-11-10, [GIs09k2bhkY 00:01:00](https://youtu.be/GIs09k2bhkY?t=60))
- Super talents let you choose most talents from each class for an extra +50. (Griffy 2025-11-10, [GIs09k2bhkY 00:01:00](https://youtu.be/GIs09k2bhkY?t=60))
- He made this quick low-edit video to answer the common question; more polished guides coming. (Griffy 2025-11-10, [GIs09k2bhkY 00:18:29](https://youtu.be/GIs09k2bhkY?t=1109))
- He believes Lava will add a way to reset legendary points later probably via the lamp in the World 5 hole. (Griffy 2025-11-10, [GIs09k2bhkY 00:00:30](https://youtu.be/GIs09k2bhkY?t=30))
- Brown 3 more salt boosts refinery; situational as it helps early game salts but is less useful as refinery gets faster. (Griffy 2025-11-10, [GIs09k2bhkY 00:14:24](https://youtu.be/GIs09k2bhkY?t=864))
- Green 1 gives gold charms in sneaking 1.5x bonus; good early for pushing masteries; late no since mastery 6 does not exist; situational. (Griffy 2025-11-10, [GIs09k2bhkY 00:19:32](https://youtu.be/GIs09k2bhkY?t=1172))
- Green 4 gives 5x bonuses from Orion and Poppy; their drop rate/stats are weak; situational early; not suggested later. (Griffy 2025-11-10, [GIs09k2bhkY 00:21:35](https://youtu.be/GIs09k2bhkY?t=1295))
- Four new artifacts: gallery trophy slots, legend talent points, bigger spelunking lore bonuses, one TBD (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
### 2024
- Star talent choices depend on game stage; start with tab one goblet of hemoglobin for healing on kill reducing food need (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:14:14](https://youtu.be/H_KxJ0Mzv7w?t=854))
- Dreamer damage gives more damage per completed equinox cloud (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:16:47](https://youtu.be/H_KxJ0Mzv7w?t=1007))
- Do not do crystal build on elemental sorcerer; crystal mobs have more health and slow kills if not one-shot (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:14:45](https://youtu.be/H_KxJ0Mzv7w?t=885))
- Boss battle spillover gives no drop rate unless weekly boss kills are done; do weekly boss if investing (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:16:47](https://youtu.be/H_KxJ0Mzv7w?t=1007))
- Max symbols of beyond on tab four to the nearest 20 levels for plus one talent level to all talents with a point (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:07:37](https://youtu.be/H_KxJ0Mzv7w?t=457))
- Next: attacks on simmer; will of the eldest and beginner best class depending on highest class level (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:14:45](https://youtu.be/H_KxJ0Mzv7w?t=885))
- Quest chungus worth maxing up to points needed for more luck (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:14:45](https://youtu.be/H_KxJ0Mzv7w?t=885))
- Tab two is dungeon damage and mega crit; take frothy malk then everything else is optional (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:15:15](https://youtu.be/H_KxJ0Mzv7w?t=915))
- Maxing telekinetic storage for another 133% carry capacity is worthwhile since you farm many materials (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:15:45](https://youtu.be/H_KxJ0Mzv7w?t=945))
- Tab three: overactive crit; filthy damage; skip rando AFK gain; stat overload 300 wisdom; dummy thick stats 56% all stats (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:16:15](https://youtu.be/H_KxJ0Mzv7w?t=975))
- Tab four monolithism gives multi-kill based on onyx statues (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:16:15](https://youtu.be/H_KxJ0Mzv7w?t=975))
- Pulsation helps mana regen at lower levels; cardiovascular for card drop chance and class exp are optional (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:15:15](https://youtu.be/H_KxJ0Mzv7w?t=915))
<!-- CLAIMS:END -->
