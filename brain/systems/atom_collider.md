---
name: atom_collider
guide_written: 2026-12-22
description: Atom Collider: state, how it works, links, plan, today
---
# Atom Collider

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistastic
- Toolbox: world-3/atom-collider (guide L94)
- AutoReview: Atom Collider
- Planner: model/atom.py
- Creator rows: 110
- Findings: none
- Checklist: [[atom_collider]]: never mentioned. Points, tweaks, creator rule
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Spend particles every day; Boron first (Griffy 2026-04-23), then cheapest useful atoms"
coverage: sourced
ladder:
  - {tier: 1, target: "Boron 40 -> 50 (alchemy upgrading)", source: "Griffy", date: "2026-04-23"}
  - {tier: 2, target: "Aluminium Stamp Supercharger 0 -> 50 (printer output feeds it)", source: "Griffy", date: "2026-01-29"}
  - {tier: 3, target: "AutoReview targets: Neon 32->50, Carbon 30->50, Fluoride 30->50, Oxygen 28->50, Magnesium 10->50", source: "AutoReview", date: "2026-11-28"}
now_path: "atoms.atoms[name~Boron].level|first"
objective: {rung: 1, now: "Boron 40/50 (next 410M), particles 61.9M", target: "Boron 50", eta_days: null}
check: {cadence: daily, who: "Autistastic", look_at: "particles vs cheapest atom; Boron cost"}
buffs:
  - {source: "Atom Collider building (Construction 130 -> 200)", world: 3, owned: true, now: 130, next: 200, owner: "Autistastic"}
triggers:
  - {when: "particles > cheapest open atom", then: "spend"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Boron is 410M, out of reach. Spend 51.5M of the 61.9M now: one level each of Aluminium, Lithium, Nitrogen, Hydrogen, Beryllium, Carbon, Oxygen, Sodium, Magnesium (all AutoReview targets), then save for Boron", stat: "particles", gain_pct: null, unblocks: [], source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:19:52", active_min: 5, wait_hr: null, cost: "61.9M particles", urgent: true}
# Filled 2026-11-28: Boron 410M, Helium 468M, Neon 44.8M. 61.9M is the parser value; confirm in game before spending
```
<!-- GOAL:END -->

## How it works
- Cost = (x3 + x1 x level) x x2^level / discounts, checked against the save. Chlorine (Lumi) and Sulfur (Jelly) are still locked.

## What matters at each stage
- Now: Magnesium, Aluminium, Silicon, Phosphorus on 5% of the particles each (my read, no creator order for them).
- When Chlorine unlocks, buy it early: big Lumi gain (Pulse DiimMepKdIs 00:27:44).

## What to skip
- Helium and Neon for now, one level costs billions. The auto option stays off (Pulse _wJJ9siUFLk 00:14:52).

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
# T253 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above, then guidance claims
# Save 20261220T1548: 17.3B particles; atom max level 64 now (base 20 + superbit 10 + compass 14 + event shop 20), ladder targets say 50; 15 of 17 open, Sulfur + Chlorine locked; Boron next level 2.17B
# FLAGS for spec review (ladder not changed): r3 Neon passed (56 vs 50); r1-r3 "now" numbers stale (Boron 45, Carbon 45, Fluoride 40, Oxygen 43, Aluminium 9)
stages:
  - {stage: "Early W7", label: "Boron 50", note: "Ladder r1: Boron first, it makes alchemy upgrading easier; spend daily buys, level Boron, repeat", source: "Griffy 2026-04-23 kD7KZ5zX6Ss 00:19:52", date: "2026-04-23",
     drivers: [{name: "Boron level", data: "account.atoms.atoms.4.level", target: 50}]}
  - {stage: "Mid W7", label: "AutoReview atoms to 50", note: "Ladder r3: Neon, Carbon, Fluoride, Oxygen, Magnesium to 50", source: "AutoReview", date: "2026-11-28",
     drivers: [{name: "Carbon level", data: "account.atoms.atoms.5.level", target: 50}, {name: "Fluoride level", data: "account.atoms.atoms.8.level", target: 50}, {name: "Oxygen level", data: "account.atoms.atoms.7.level", target: 50}, {name: "Magnesium level", data: "account.atoms.atoms.11.level", target: 50}, {name: "Neon level", data: "account.atoms.atoms.9.level", target: 50}]}
  - {stage: "Mid W7", label: "Aluminium Stamp Supercharger 50", note: "Ladder r2: printer output feeds it; Pulse 2026-09-15 r43UqKC2axI 00:11:22: supercharger can be maxed now and feeds tome", source: "Griffy", date: "2026-01-29",
     drivers: [{name: "Aluminium level", data: "account.atoms.atoms.12.level", target: 50}]}
  - {stage: "Late W7", label: "Unlock Sulfur, push it to the 40s", note: "New atom unlocks from a Jelly Operator obstruction bonus (Pulse 2026-09-18 1r5m4CvmZ-0 00:02:33); bottom W3 blood cell atom is easy to push to the 40s-50s", source: "Pulse 2026-09-22 s5M5dcdwXc4 00:07:42", date: "2026-09-22",
     drivers: [{name: "Sulfur locked", data: "account.atoms.atoms.15.locked", target: false}, {name: "Sulfur level", data: "account.atoms.atoms.15.level", target: 40}]}
  - {stage: "Late W7", label: "Unlock Chlorine (Lumi)", note: "New atom is very expensive but a big additive Lumi gain, worth it early", source: "Pulse 2026-10-19 DiimMepKdIs 00:27:44", date: "2026-10-19",
     drivers: [{name: "Chlorine locked", data: "account.atoms.atoms.16.locked", target: false}, {name: "Chlorine level", data: "account.atoms.atoms.16.level"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (102, newest first)
### 2026
- Much is maxed but sodium 27 minutes and magnesium 3 hours; spend atoms; reprinting will unlock atom generation. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- Omnifaw uses atoms; redo copper prints from statue week to be flushed with atoms (Pulse 2026-11-09, [HBSm_S8tUEY 00:08:42](https://youtu.be/HBSm_S8tUEY?t=522))
- Keep the atom collider auto option off; it converts anyway and having it on risks a fat-finger button nuking your storage. (Pulse 2026-10-31, [_wJJ9siUFLk 00:14:52](https://youtu.be/_wJJ9siUFLk?t=892))
- Star crypt atom is useless; he wasted atoms buying it. (Pulse 2026-10-21, [WBhBkFer4bc 00:11:49](https://youtu.be/WBhBkFer4bc?t=709))
- Atoms boost gives plus one level; he says front runners are in the 32-33 range with maybe a couple 34s. (Pulse 2026-10-21, [WBhBkFer4bc 00:11:19](https://youtu.be/WBhBkFer4bc?t=679))
- Helium atom is very expensive to level; he is only at about 20 of 71. (Pulse 2026-10-21, [WBhBkFer4bc 00:12:19](https://youtu.be/WBhBkFer4bc?t=739))
- Helium doesn't work for the majority of power per 10 resource things anyway. (Pulse 2026-10-21, [WBhBkFer4bc 00:12:50](https://youtu.be/WBhBkFer4bc?t=770))
- Options for extra Lumi: extra loony games (boring, 15-17 hours per rank), doublers, cooking speed, shrines (10% additive loony), atoms; he chose missions. (Pulse 2026-10-20, [QoNVVZXJwcg 00:08:07](https://youtu.be/QoNVVZXJwcg?t=487))
- New collider atom is very expensive but a fat additive increase to Lumi gains, very much worth it early. (Pulse 2026-10-19, [DiimMepKdIs 00:27:44](https://youtu.be/DiimMepKdIs?t=1664))
- In hindsight he'd have focused the second column and raced the new World 3 bottom atom sooner; it is expensive and a significant non-additive boost. (Pulse 2026-10-18, [d5rlLej6x8U 00:17:50](https://youtu.be/d5rlLej6x8U?t=1070))
- Push Cal into atom range plus damage bubbles which are additive and master class bubbles; get them within atom range (Pulse 2026-10-16, [R2Tm1pY_1Ls 00:04:35](https://youtu.be/R2Tm1pY_1Ls?t=275))
- Tachyon is easiest to get into atom range because it uses monster materials that you can print (Pulse 2026-10-16, [R2Tm1pY_1Ls 00:04:35](https://youtu.be/R2Tm1pY_1Ls?t=275))
- Recycled particle upgrades is easy D tier, maybe the worst on the board; if you log in you would just use atom clicks instead. (Pulse 2026-09-25, [UrAwekQpjOE 00:02:34](https://youtu.be/UrAwekQpjOE?t=154))
- Recycled particle (unspent) gets D minus. (Pulse 2026-09-25, [UrAwekQpjOE 00:37:34](https://youtu.be/UrAwekQpjOE?t=2254))
- Unspent/recycled previously D and still D. (Pulse 2026-09-25, [UrAwekQpjOE 00:43:49](https://youtu.be/UrAwekQpjOE?t=2629))
- Recycled particle upgrades spends 100% of alternate particle upgrades daily evenly across the first bubbles of each color for free, but requires logging in. (Pulse 2026-09-25, [UrAwekQpjOE 00:02:03](https://youtu.be/UrAwekQpjOE?t=123))
- World three atom at the bottom for blood cells is easy to max; should reach the 40s and 50s (Pulse 2026-09-22, [s5M5dcdwXc4 00:07:42](https://youtu.be/s5M5dcdwXc4?t=462))
- The account is not ready for Atom Collider so postpone it. (Griffy 2026-09-21, [KHuU392EW-4 00:39:21](https://youtu.be/KHuU392EW-4?t=2361))
- Sulfur atom cannot be obtained initially; needs the second jelly operator, unlocked via the opal pendant five past the initial unlock. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- The Sulfur atom boosts blood cells and unlocks from the second jelly. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Fixed negative nova dust bug affecting top endgamers (Pulse 2026-09-18, [1r5m4CvmZ-0 00:11:12](https://youtu.be/1r5m4CvmZ-0?t=672))
- New atom unlocks from one of the jelly operator obstruction bonuses (Pulse 2026-09-18, [1r5m4CvmZ-0 00:02:33](https://youtu.be/1r5m4CvmZ-0?t=153))
- Underinvesting in bravery; atoms useful for atom collider; supercharger and bucks generator could be maxed now and feed into tome (Pulse 2026-09-15, [r43UqKC2axI 00:11:22](https://youtu.be/r43UqKC2axI?t=682))
- Atoms and collider have some really strong stuff and are worth caring about. (Pulse 2026-09-08, [0xjp2t-iukY 00:22:59](https://youtu.be/0xjp2t-iukY?t=1379))
- Put atoms into bubbles that only have dozens of resources; push Cod Frey as fast as possible. (Pulse 2026-09-04, [ofuB4YV8gkM 00:15:30](https://youtu.be/ofuB4YV8gkM?t=930))
- Void Walker becomes important for atom farming once the printer setup is established. (Griffy 2026-08-03, [ypb7kpQov30 00:11:11](https://youtu.be/ypb7kpQov30?t=671))
- Cover account fish needs with prints while retaining at least one large copper print for atoms. (Griffy 2026-08-03, [ypb7kpQov30 00:07:37](https://youtu.be/ypb7kpQov30?t=457))
- Log prints are usually the second-largest atom source behind ore; two Arcane Cultists provide another major atom source. (Griffy 2026-08-03, [ypb7kpQov30 00:15:16](https://youtu.be/ypb7kpQov30?t=916))
- Higgs boson is a top priority since atoms are hypercritical for bonus scaling. (Will309 2026-06-24, [MQBw6P4Rozc 0:0](https://youtu.be/MQBw6P4Rozc?t=0))
- Super secret black market Higgs boson gives all atoms plus 20 max level. (Will309 2026-06-24, [MQBw6P4Rozc 0:0](https://youtu.be/MQBw6P4Rozc?t=0))
- Prioritize Boron because it makes alchemy upgrading much easier. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:19:52](https://youtu.be/kD7KZ5zX6Ss?t=1192))
- Spend all daily atom purchases then upgrade Boron and repeat to obtain extra purchases. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:20:55](https://youtu.be/kD7KZ5zX6Ss?t=1255))
- Acquire a Dementia sample to support reaching Boron quickly. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:20:55](https://youtu.be/kD7KZ5zX6Ss?t=1255))
- Upgrading Boron resets remaining daily atom bubble purchases to the newly available allowance. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:20:24](https://youtu.be/kD7KZ5zX6Ss?t=1224))
- Sushi unlocks an atom that increases buck gain. (Griffy 2026-04-01, [wxcTXTKzUB8 00:00:53](https://youtu.be/wxcTXTKzUB8?t=53))
- Beryllium's Meritocracy bonus multiplies daily Post Office boxes while consuming at most one Silver Pen. (Griffy 2026-02-14, [Ks4F_wrmVRA 00:01:03](https://youtu.be/Ks4F_wrmVRA?t=63))
- The creator lists believing the atom collider does nothing while disabled as a misconception. (Griffy 2026-01-29, [dliS5ZjijlA 02:42:11](https://youtu.be/dliS5ZjijlA?t=9731))
- Extra printer production remains useful for aluminum atom upgrades in endgame. (Griffy 2026-01-29, [Rr5KiEflTWE 00:13:44](https://youtu.be/Rr5KiEflTWE?t=824))
### 2025
- Store fish samples plus one copper sample because mining produces the largest sample for atom generation. (Griffy 2025-12-27, [KZH_HUZf8rc 01:13:15](https://youtu.be/KZH_HUZf8rc?t=4395))
- Yellow 4 spends all unspent alternative particles; unsure if it needs login; he would not suggest it and says to keep spending particles yourself. (Griffy 2025-11-10, [GIs09k2bhkY 00:02:02](https://youtu.be/GIs09k2bhkY?t=122))
- Hole (world 5) and atom collider fluoride also give huge cooking speed bonuses (Griffy 2025-05-14, [gLMTu-KUyX8 00:02:01](https://youtu.be/gLMTu-KUyX8?t=121))
- Deathbringer bonuses felt stronger overall; you get 20 extra atom levels but many cost reduction talents feel like filler. (Griffy 2025-05-08, [bILOxu4ZSXo 00:06:02](https://youtu.be/bILOxu4ZSXo?t=362))
- Atom reduction is mainly used for power upscaling; neon is upgraded last in the atom collider (Griffy 2025-04-29, [2uttzGUkj6o 00:30:09](https://youtu.be/2uttzGUkj6o?t=1809))
### 2024
- Oak logs and copper ore are later used to farm atoms for the atom collider. (Griffy 2024-12-07, [IYnjSm2ssxA 00:04:04](https://youtu.be/IYnjSm2ssxA?t=244))
- The atom collider gets a new use: he spent 4.5 billion atoms to reach level 156 on ring per hour; the sixth improvement isn't in the game yet. (Nocturne 2024-11-29, [WxZMzlfPB1s 00:44:12](https://youtu.be/WxZMzlfPB1s?t=2652))
- Atom collider neon gives more total damage (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:25:00](https://youtu.be/H_KxJ0Mzv7w?t=1500))
- Take atom collider off; he is far from it and the resources could be better spent elsewhere (Griffy 2024-10-06, [R3YZ6D-EHHE 00:20:12](https://youtu.be/R3YZ6D-EHHE?t=1212))
- He has no 3D printing set up (more prints on toilet logs than oak logs) and probably an atom collider; both are too early to touch. (Griffy 2024-09-01, [d3A2hYegsm4 00:01:31](https://youtu.be/d3A2hYegsm4?t=91))
- Isotope Discovery super bit for 90q red bits gives bonuses plus 10, so boron bubbles go to 70 instead of 50, an extra 40 bubbles a day. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:06:07](https://youtu.be/gWnmQ6u_2oY?t=367))
- On map change, materials over a billion and 50 million in storage are taken out and converted to atoms; keeping them in inventory avoids this. (Griffy 2024-08-01, [gWnmQ6u_2oY 00:07:37](https://youtu.be/gWnmQ6u_2oY?t=457))
- Crystal printer is top of S tier; needed for atom collider green stacking and monster prints for refinery (Griffy 2024-04-27, [25bteJumfjg 00:11:19](https://youtu.be/25bteJumfjg?t=679))
- Emporium MSA expanders boost MSA totalizer and town level exemption removes the underleveled penalty for stamps (Nocturne 2024-04-13, [HxHr785Sw2E 00:25:15](https://youtu.be/HxHr785Sw2E?t=1515))
- Emporium unlocks 100% extra jade from MSA totalizer depending on waves cleared in world 3 (Nocturne 2024-04-13, [HxHr785Sw2E 00:31:19](https://youtu.be/HxHr785Sw2E?t=1879))
- Helium power stacker affects talents needing power of 10 like meat shank giving significant damage with more atoms (Nocturne 2024-03-09, [6fMTZLYHLuM 00:18:54](https://youtu.be/6fMTZLYHLuM?t=1134))
- Top left and bottom right chips double cards; doubling snel and sash gives an extra 102%. (Griffy 2024-03-01, [vu1BVWa0gJ0 00:04:04](https://youtu.be/vu1BVWa0gJ0?t=244))
### 2023
- Strongly suggests two Elemental Sorcerers for the highest log prints for atom particles and faster soul charge (Griffy 2023-12-19, [XZWmzWC1_W4 00:04:35](https://youtu.be/XZWmzWC1_W4?t=275))
- Particles are sparse with Siege Breaker so its 3D printing is weak (Griffy 2023-12-19, [XZWmzWC1_W4 00:03:03](https://youtu.be/XZWmzWC1_W4?t=183))
- In maintenance mode use hydrogen as a weekly objective when not leveling so you do not overcap and lose progress (Griffy 2023-11-20, [8mCjENh18nA 00:00:31](https://youtu.be/8mCjENh18nA?t=31))
- Hydrogen atom bonus from the atom collider decreases stamp cost per day over time up to 90% (Griffy 2023-11-20, [8mCjENh18nA 00:00:31](https://youtu.be/8mCjENh18nA?t=31))
- Boron upgrades alchemy bubbles using atom particles instead of materials up to 50 a day if bubble is past 100 million materials (Griffy 2023-11-20, [8mCjENh18nA 00:02:33](https://youtu.be/8mCjENh18nA?t=153))
- Boron bubble upgrades make 3D printer much more manageable (Griffy 2023-11-20, [8mCjENh18nA 00:03:04](https://youtu.be/8mCjENh18nA?t=184))
- Unlocking all bubbles unlocks lithium from atom collider giving the no bubble left behind perk in world 4 (Griffy 2023-11-20, [8mCjENh18nA 00:02:33](https://youtu.be/8mCjENh18nA?t=153))
- Upgrade the helium particle as high as possible. (Nocturne 2023-09-29, [daAA05qLfBA 00:02:03](https://youtu.be/daAA05qLfBA?t=123))
- Helium bonus from atom collider gives power-of-10 multipliers to talent bonuses like invasive species. (Nocturne 2023-09-14, [25yYNTlhXvI 00:23:10](https://youtu.be/25yYNTlhXvI?t=1390))
- Atom collider helium talent power stacker is important for the souls talent which scales with forest souls in bank (Nocturne 2023-09-05, [Zf-w8n2wt-w 00:14:48](https://youtu.be/Zf-w8n2wt-w?t=888))
- Helium bubble talent power stacker adds zeros to resources for telekinetic logs; level six gives six more zeros so much more catching efficiency. (Nocturne 2023-08-20, [0WwgOEjn99s 00:19:57](https://youtu.be/0WwgOEjn99s?t=1197))
- Atom Split is C tier and not a priority. (Griffy 2023-08-17, [C2NnNlefhBc 00:06:38](https://youtu.be/C2NnNlefhBc?t=398))
- Good early-to-mid discount but like other bargain tags becomes garbage late game since you'll get atoms ASAP; bottom of pack. (Griffy 2023-08-17, [C2NnNlefhBc 00:08:41](https://youtu.be/C2NnNlefhBc?t=521))
- Atom Split gives percent lower particle cost for upgrading atoms; costs tremor worms; omega late bubble; 6410 atoms at 1 billion? (Griffy 2023-08-17, [C2NnNlefhBc 00:06:38](https://youtu.be/C2NnNlefhBc?t=398))
- Leaf thief matters with enough leaves in storage; atom collider makes it worthwhile even with 10 to 100 leaves. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:10:52](https://youtu.be/xbgzLX2lQWU?t=652))
- Deforesting all doubt makes wisdom give more chopping efficiency; third most important tab 2 talent. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:10:52](https://youtu.be/xbgzLX2lQWU?t=652))
- Helium atom adds to power-of-10 talents like leaf thief (currently plus 6 zeros); level it each time you reach the next tier. (Nocturne 2023-08-12, [xbgzLX2lQWU 00:28:39](https://youtu.be/xbgzLX2lQWU?t=1719))
- Level helium atom as much as possible; it gives more copper collector tiers and a huge efficiency bonus (Nocturne 2023-08-05, [97YE6IGmZWs 00:27:43](https://youtu.be/97YE6IGmZWs?t=1663))
- Getting unused towers (Pulse Mage and Fireball Lobber) above level 50 with the Atom Collider gives extra damage to towers and helps wave clear. (Nocturne 2023-05-15, [ri8oIdW5QlA 00:00:30](https://youtu.be/ri8oIdW5QlA?t=30))
- Atom Collider Carbon unlock gives +2 maximum levels to all Wizard towers. (Nocturne 2023-05-15, [ri8oIdW5QlA 00:02:05](https://youtu.be/ri8oIdW5QlA?t=125))
- Each tower level above 50 gives each tower an additional 2% damage. (Nocturne 2023-05-15, [ri8oIdW5QlA 00:02:05](https://youtu.be/ri8oIdW5QlA?t=125))
- Atom Collider bonuses can give basically 100% more damage over time allowing more waves to be completed. (Nocturne 2023-05-15, [ri8oIdW5QlA 00:24:53](https://youtu.be/ri8oIdW5QlA?t=1493))
- Elemental Sorcerer has one of the highest log prints in the game for your atom collider. (Griffy 2023-04-27, [7r3XuHcwgNs 00:01:02](https://youtu.be/7r3XuHcwgNs?t=62))
- Flat 20 percent reduction to atom costs for atom collider is massive if you are at that part of the game (Griffy 2023-04-03, [WsVRT090aPo 00:01:00](https://youtu.be/WsVRT090aPo?t=60))
- Omniphau blessing levels with atom particles for more Divinity gain; requires good sampling. (Nocturne 2023-03-12, [Bjn41i64gKc 00:13:20](https://youtu.be/Bjn41i64gKc?t=800))
- Atom Collider oxygen atom gives +10 max talent level for one upgrade and later raises library refresh charge. (Griffy 2023-02-19, [Ix_O80Stxw8 00:03:04](https://youtu.be/Ix_O80Stxw8?t=184))
- Other checkout speed sources: Biblio stamp (World 3 snow) and the Vile Chalker Chug doom souls vial; Fortune Cookie meal in W4 cooking; oxygen atom. (Griffy 2023-02-19, [Ix_O80Stxw8 00:02:34](https://youtu.be/Ix_O80Stxw8?t=154))
- King of the Remembered printer output doesn't count with the atom collider; the collider is specifically materials. (Griffy 2023-01-31, [5rbPPdbqPc8 00:02:32](https://youtu.be/5rbPPdbqPc8?t=152))
- Atom collider was crashing some players games and that has officially been fixed (Griffy 2023-01-20, [rIytBg7TX7w 00:02:03](https://youtu.be/rIytBg7TX7w?t=123))
- Atom collider threshold changed from 1 billion to 1.05 billion for bubbles costing 1 billion per upgrade; you keep your green stacks (Griffy 2023-01-20, [rIytBg7TX7w 00:02:03](https://youtu.be/rIytBg7TX7w?t=123))
- Atom collider is built in construction at the very last one at the top. (Griffy 2023-01-11, [6boPDHrTY7s 00:00:00](https://youtu.be/6boPDHrTY7s?t=0))
- Start farming atoms by having all characters 3D print the very first material of their skill. (Griffy 2023-01-11, [6boPDHrTY7s 00:01:32](https://youtu.be/6boPDHrTY7s?t=92))
- Examples: miner prints copper ore; chopper prints oak logs; bug catcher prints flies. (Griffy 2023-01-11, [6boPDHrTY7s 00:01:32](https://youtu.be/6boPDHrTY7s?t=92))
- Change the conversion threshold before turning it on; default 15 million converts everything above that in storage into atoms. (Griffy 2023-01-11, [6boPDHrTY7s 00:00:31](https://youtu.be/6boPDHrTY7s?t=31))
- Atom collider costs nello salts and shattered skulls (Purgatory stalker base material). (Griffy 2023-01-11, [6boPDHrTY7s 00:00:00](https://youtu.be/6boPDHrTY7s?t=0))
- Version 1.72 introduces the atom collider. (Griffy 2023-01-11, [6boPDHrTY7s 00:00:00](https://youtu.be/6boPDHrTY7s?t=0))
- Before the update the bubble was a chance at two times atoms; he thinks the new permanent version is a better trade-off. (Griffy 2023-01-11, [6boPDHrTY7s 00:01:32](https://youtu.be/6boPDHrTY7s?t=92))
- Atom collider is a buffing tool like a later-game Salt Lick but uses atoms instead of salts. (Griffy 2023-01-11, [6boPDHrTY7s 00:00:00](https://youtu.be/6boPDHrTY7s?t=0))
- Once built the atom collider appears at the top of World 3 next to the EZ totem. (Griffy 2023-01-11, [6boPDHrTY7s 00:00:00](https://youtu.be/6boPDHrTY7s?t=0))
- Any materials count not specific ones so highest print numbers matter. (Griffy 2023-01-11, [6boPDHrTY7s 00:02:02](https://youtu.be/6boPDHrTY7s?t=122))
- He lost his stacks by turning it on with default threshold and must regrind 3D prints. (Griffy 2023-01-11, [6boPDHrTY7s 00:00:31](https://youtu.be/6boPDHrTY7s?t=31))
- Helium gives power of 10 resource talents an extra stack which can be very strong when leveled. (Griffy 2023-01-11, [6boPDHrTY7s 00:01:01](https://youtu.be/6boPDHrTY7s?t=61))
- Hydro drink upgrade decreases stamp costs over time so you do not need huge carry capacity for upgrades. (Griffy 2023-01-11, [6boPDHrTY7s 00:01:01](https://youtu.be/6boPDHrTY7s?t=61))
- New yellow bubble in the cauldron makes Tremor worms base material cost cheaper for the collider. (Griffy 2023-01-11, [6boPDHrTY7s 00:01:01](https://youtu.be/6boPDHrTY7s?t=61))
- Getting one particle needs a total of 10 million resources traded into upgrades. (Griffy 2023-01-11, [6boPDHrTY7s 00:01:32](https://youtu.be/6boPDHrTY7s?t=92))
### 2022
- Buy the liquid cauldrons in order: water, then nitrogen, then dense water (Griffy 2022-08-25, [9_xLy8t0MNA 00:02:02](https://youtu.be/9_xLy8t0MNA?t=122))
- Bleach cauldron is S tier; new players should buy at least one and it stays S tier late game (Griffy 2022-08-25, [9_xLy8t0MNA 00:02:02](https://youtu.be/9_xLy8t0MNA?t=122))
<!-- CLAIMS:END -->
