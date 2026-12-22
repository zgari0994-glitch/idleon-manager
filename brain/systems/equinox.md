---
name: equinox
guide_written: 2026-12-22
description: Equinox: state, how it works, links, plan, today
---
# Equinox

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: world-3/equinox (guide L95)
- AutoReview: Equinox
- Planner: model/equinox.py
- Creator rows: 130
- Findings: none
- Open gaps: 39: Breezy Battle (10) + Citric Conflict (28): one-time proper push plan; worship 500+ needed for Equinox + Menagerie
- Checklist: [[equinox]] needs X ladles at once; ladle spend must check this (was told to spend them on 11-20)
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Dreams 21 -> 76 and Equinox upgrades to their caps; ladles held for Equinox needs"
coverage: partial   # audit 2026-11-28: r1-r3 Griffy 2026-03-10 UGgnjvIRdms; exact levels = AutoReview
ladder:
  - {tier: 1, target: "Recommended upgrades: Equinox Symbols, Voter Rights, Nonstop Studies", source: "AutoReview", date: "2026-11-28"}
  - {tier: 2, target: "Laboratory Fuse 0 -> 10, Metal Detector 0 -> 20, Slow Roast Wiz 6 -> 19 cap, Matching Scims 20 -> 27 cap", source: "AutoReview", date: "2026-11-28"}
  - {tier: 3, target: "Dreams 22, 27, 29, 32, 33, 35 (raise upgrade caps); Nightmares need Research: Equinox Nightmares", source: "AutoReview", date: "2026-11-28"}
now_path: "equinox.completedClouds"
objective: {rung: 1, now: "21/76 dreams, bar 4.06K/5.49K at 822/hr", target: null, eta_days: null}
check: {cadence: daily, who: "Autistopher", look_at: "bar full? which dream is next"}
buffs:
  - {source: "Leek Spirit x3.5 fill rate (Griffy 2026-07-19); Liquidvestment 11/11 (S tier, Griffy)", world: 3, owned: null, now: "822/hr", next: null, owner: "Autistopher"}
triggers:
  - {when: "bar full", then: "spend on the next recommended upgrade"}
  - {when: "Bob Joe Pickle count hits 100", then: "do the Equinox unlock (Zack 2026-11-21)"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Work the next dream (29 / 32 per AutoReview) and buy Laboratory Fuse when the bar fills", stat: "equinox", gain_pct: null, unblocks: ["lab_bonuses"], source: "AutoReview", active_min: 5, wait_hr: 2, cost: null, urgent: false}
# GAP 39 open (Breezy Battle 10 + Citric Conflict 28 push plan, worship 500+); ladle count needed at once not in parser
# audit 2026-11-28: r1 Equinox Symbols: Griffy 2026-04-23 kD7KZ5zX6Ss 00:22:27 (bonus talent levels like Rift Slug). Voter Rights / Nonstop Studies: no claim, AutoReview pick.
# audit 2026-11-28: r2 Slow Roast Wiz + Liquidvestment priority: Griffy 2026-03-10 UGgnjvIRdms 00:32:46. Lab Fuse / Metal Detector / Matching Scims levels = AutoReview.
# audit 2026-11-28: r3 Dreams raise caps: Griffy 2026-03-10 UGgnjvIRdms 00:30:12 + 00:33:16 (upgrade Dreams periodically).
# GAP: no creator claim on Voter Rights, Nonstop Studies, Lab Fuse, Metal Detector, Matching Scims
```
<!-- GOAL:END -->

## How it works
- One full bar buys one level. Equinox Symbols is +1 to every talent on every character per level, 24 levels.

## What matters at each stage
- Now: Equinox Symbols (Will309 YP8s3zN6tSM, 0NVSqow7ohc; Pulse gW6tm8ZXZY0 names it a top talent level source). Then Nonstop Studies when it unlocks, then Slow Roast Wiz and Metal Detector.
- Clear dreams, they unlock more (Griffy kYTVia8QCh4).

## What to skip
- Food Lust, always (Will309 ZbaPEpGKh7I). Voter Rights until the ones above are in (nYM6fZECXTs).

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
# T250 queue 96 stages block. Stage tag per row = my read (no creator named stages); rows from the approved GOAL ladder above
# Save 20261220T1548: 31 dreams done (ladder objective said 21), 5 active. Symbols 0/24, Voter Rights 0/30, Nonstop Studies locked, Lab Fuse 0/10, Metal Detector 0/21, Slow Roast Wiz 11/26, Matching Scims 37/38
# Dream N = challenges index N-1 (dream 22 = Bobjoepickle vial, +5 Faux Jewels cap). Done = not locked and not active
# FLAGS for spec review (ladder not changed): r2 Matching Scims 27 passed (37), Slow Roast cap is 26 not 19; r3 dreams 27, 29, 32, 33 already done; Griffy 2026-04-23 kD7KZ5zX6Ss 00:22:27 says do not prioritize Lab Fuse (r2 lists it)
stages:
  - {stage: "Mid W7", label: "Symbols, Voter Rights, Nonstop Studies", note: "Ladder r1; voters and non-stop first if not maxed, then Symbols. Targets = save caps", source: "Pulse 2026-09-04 ofuB4YV8gkM 00:18:06", date: "2026-09-04",
     drivers: [{name: "Equinox Symbols level", data: "account.equinox.upgrades.10.lvl", target: 24}, {name: "Voter Rights level", data: "account.equinox.upgrades.11.lvl", target: 30}, {name: "Nonstop Studies unlocked", data: "account.equinox.upgrades.12.unlocked", target: true}]}
  - {stage: "Mid W7", label: "Lab Fuse, Metal Detector, Slow Roast, Scims", note: "Ladder r2 levels (AutoReview); Slow Roast Wiz is a main reason for Equinox", source: "Griffy 2026-03-10 UGgnjvIRdms 00:32:46", date: "2026-03-10",
     drivers: [{name: "Laboratory Fuse level", data: "account.equinox.upgrades.6.lvl", target: 10}, {name: "Metal Detector level", data: "account.equinox.upgrades.7.lvl", target: 20}, {name: "Slow Roast Wiz level", data: "account.equinox.upgrades.5.lvl", target: 19}, {name: "Matching Scims level", data: "account.equinox.upgrades.4.lvl", target: 27}]}
  - {stage: "Late W7", label: "Cap-raising dreams, then all 76", note: "Ladder r3: dreams 22 and 35 still open (27, 29, 32, 33 done); Nightmares need Research: Equinox Nightmares (no driver)", source: "Griffy 2026-03-10 UGgnjvIRdms 00:30:12", date: "2026-03-10",
     drivers: [{name: "Dream 22 (Bobjoepickle vial Lv 2)", data: "account.equinox.challenges.21.current", target: 2}, {name: "Dream 35 (all sneaking hats)", data: "account.equinox.challenges.34.current", target: 15}, {name: "Dreams done", data: "account.equinox.completedClouds", target: 76}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (136, newest first)
### 2026
- All-stat ring defaults to best because it has no challenges. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Pack has a class XP multi and a decent Equinox bar fill rate. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Max Shades of K, then Slow Roast Wiz and Matching Scims; skip Food Lust. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Don't put anything in diffuse; it's bad. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Equinox focus: get Shades of K maxed first. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Then slow roast witch? and massing Sims?. (Will309 2026-12-18, [ZbaPEpGKh7I 0:0](https://youtu.be/ZbaPEpGKh7I?t=0))
- Nonstop Studies and Equinox Symbols, then Matching Scims, Slow Roast Wiz and Metal Detector; never Food Lust. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- Food lust is never worth investing; jewels are last (additive but gray area); voodoo rights not great at this point. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- Equinox priority: nonstop studies then equinox symbols then split between sims and wiz and metal detector. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- He fell for the meme and lost three in equinox. (Will309 2026-12-16, [YP8s3zN6tSM 0:0](https://youtu.be/YP8s3zN6tSM?t=0))
- Later ore muncher upgrades include artifact find chance multiplier and Equinox bar fill rate. (Pulse 2026-12-15, [FuHvqqMZ-DQ 0:0](https://youtu.be/FuHvqqMZ-DQ?t=0))
- Split Equinox between Metal Detector and Slow Roast Wiz until Equinox Symbols, then hard invest there, then Nonstop Studies. (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- Only focus on splitting between metal detector and slow roast wiz; he fell for the meme. (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- Once Equinox symbols unlock invest hard in them and eventually go nonstop studies. (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- Prioritize clearing dreams to unlock more upgrades over Shades of K. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Skip shades of K; unlock more dreams first, working on green stacks and flurbo stat maxing. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Reach first five waves on first six tower defense and worship, finish boss battle on five difficulties for extra bonus. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Overflow liquid goes into cap and rate, so capping overnight still helps. (Griffy 2026-12-03, [kYTVia8QCh4 0:0](https://youtu.be/kYTVia8QCh4?t=0))
- Don't put anything in the food list (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Don't put anything into Voters Rights for now; only do it if everything else is done (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Max symbols and non-stop studies first; then split between Sims slow roast Whiz and metal detector (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Voter Rights is low tier until Symbols, Nonstop Studies, Slow Roast and Metal Detector are well invested. (Will309 2026-12-03, [nYM6fZECXTs 0:0](https://youtu.be/nYM6fZECXTs?t=0))
- Goal is permanent cranium cooking uptime; biggest hindrance will be Equinox upgrades (Griffy 2026-11-22, [Px-c27K3Kh4 0:0](https://youtu.be/Px-c27K3Kh4?t=0))
- Equinox symbols in W3 give 69 all talent levels. (Pulse 2026-11-18, [gW6tm8ZXZY0 0:0](https://youtu.be/gW6tm8ZXZY0?t=0))
- Symbols of Beyond on the fourth equinox tab give an extra 22 talent levels. (Pulse 2026-11-18, [gW6tm8ZXZY0 0:0](https://youtu.be/gW6tm8ZXZY0?t=0))
- Summoning in W6 gives 89 extra library max and extra equinox levels. (Pulse 2026-11-18, [gW6tm8ZXZY0 0:0](https://youtu.be/gW6tm8ZXZY0?t=0))
- Equinox bar rate 4.4x is a true strong multiplier turning 9M per hour into 36M and is much better than drop rate; sailing cap XP is bad. (Pulse 2026-10-31, [_wJJ9siUFLk 00:38:29](https://youtu.be/_wJJ9siUFLk?t=2309))
- Equinox is the only good option in this weekly vote. (Pulse 2026-10-28, [PWk2JH4H7MU 00:00:31](https://youtu.be/PWk2JH4H7MU?t=31))
- New lock-in function from Royal Guardian needs a cloud save to activate; do not set and forget or you lose bar progress. (Pulse 2026-10-28, [PWk2JH4H7MU 00:00:31](https://youtu.be/PWk2JH4H7MU?t=31))
- Equinox is heavily time gated and ballot is a multi; everything in Equinox except food lost relevance. (Pulse 2026-10-28, [PWk2JH4H7MU 00:00:31](https://youtu.be/PWk2JH4H7MU?t=31))
- Equinox becomes even more relevant with menagerie. (Pulse 2026-10-28, [PWk2JH4H7MU 00:00:31](https://youtu.be/PWk2JH4H7MU?t=31))
- Equinox lock in for the Farmer Joe shelf upgrade only levels when you cloud save; some say swapping characters works. (Pulse 2026-10-20, [IWFdzzn5_UY 00:11:41](https://youtu.be/IWFdzzn5_UY?t=701))
- Obsolete No More is S tier because it is meta defining. (Pulse 2026-09-25, [UrAwekQpjOE 00:03:04](https://youtu.be/UrAwekQpjOE?t=184))
- Obsolete No More is a one pointer for a meta defining upgrade so S+. (Pulse 2026-09-25, [UrAwekQpjOE 00:37:34](https://youtu.be/UrAwekQpjOE?t=2254))
- Obsolete No More: the Equinox Valley metal detector bonus no longer resets when you find a new best nugget; meta for pushing deeper into nugget. (Pulse 2026-09-25, [UrAwekQpjOE 00:03:04](https://youtu.be/UrAwekQpjOE?t=184))
- Buy Bob Joe Pickles because they are needed for an Equinox mechanic. (Griffy 2026-09-21, [KHuU392EW-4 00:35:41](https://youtu.be/KHuU392EW-4?t=2141))
- Equinox penguins are FOMO for equinox bar fill rate (Pulse 2026-09-18, [1r5m4CvmZ-0 00:06:07](https://youtu.be/1r5m4CvmZ-0?t=367))
- Fixed bug where mob will drop chance for royal garden became lower after 100 drops in certain cases (Pulse 2026-09-18, [1r5m4CvmZ-0 00:12:43](https://youtu.be/1r5m4CvmZ-0?t=763))
- Equinox bar fill rate gives the most use as the most time-gated mechanic with the least interaction. (Pulse 2026-09-16, [G3Xku_dLfII 00:00:00](https://youtu.be/G3Xku_dLfII?t=0))
- The strongest merit choice this week is still Equinox. (Pulse 2026-09-16, [G3Xku_dLfII 00:00:31](https://youtu.be/G3Xku_dLfII?t=31))
- Some necessary equinox pickups like equinox symbols; do voters and non-stop abilities first if not maxed. (Pulse 2026-09-04, [ofuB4YV8gkM 00:18:06](https://youtu.be/ofuB4YV8gkM?t=1086))
- Equinox is its own multiplier but don't invest hard because research and banner are better; band-aid fix for damage. (Pulse 2026-09-04, [ofuB4YV8gkM 00:18:06](https://youtu.be/ofuB4YV8gkM?t=1086))
- Fountain damage multi is a true multi and good for clickers and monument. Swinging sword is also a multi. (Pulse 2026-09-04, [ofuB4YV8gkM 00:17:33](https://youtu.be/ofuB4YV8gkM?t=1053))
- Equinox bar fill rate boosts are still rare in the game. (Pulse 2026-09-02, [oRTdKQdYJv0 00:11:13](https://youtu.be/oRTdKQdYJv0?t=673))
- Kill per kill ballot can be further boosted through equinox and the voters right node. (Pulse 2026-08-02, [GLO-nvn_VcU 00:03:36](https://youtu.be/GLO-nvn_VcU?t=216))
- Leek Spirit multiplies Equinox bar fill rate by 3.5. (Griffy 2026-07-19, [8C9vFwK6bUg 00:09:42](https://youtu.be/8C9vFwK6bUg?t=582))
- Farm Bloodbones with damage and drop-rate bonuses after pushing there for Equinox. (Griffy 2026-05-03, [ycZCe2N0Uzc 00:25:59](https://youtu.be/ycZCe2N0Uzc?t=1559))
- Raise Liquid Investment to ninety-nine percent for strong Cranium Cooking farming support. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:21:26](https://youtu.be/kD7KZ5zX6Ss?t=1286))
- Slow Roast Wiz is important for high tower-defense progression. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:21:57](https://youtu.be/kD7KZ5zX6Ss?t=1317))
- Metal Detector helps obtain larger nuggets. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:21:57](https://youtu.be/kD7KZ5zX6Ss?t=1317))
- Do not prioritize Laboratory Fuse or Food Lust. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:22:27](https://youtu.be/kD7KZ5zX6Ss?t=1347))
- Leave these upgrades until more important Equinox bonuses are completed. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:22:27](https://youtu.be/kD7KZ5zX6Ss?t=1347))
- Leave Matching Scims alone initially. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:21:26](https://youtu.be/kD7KZ5zX6Ss?t=1286))
- Combine Metal Detector with the no-reset nugget talent to keep improving nugget progression. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:21:57](https://youtu.be/kD7KZ5zX6Ss?t=1317))
- Equinox Symbols adds bonus talent levels similarly to Rift Slug. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:22:27](https://youtu.be/kD7KZ5zX6Ss?t=1347))
- Unlock Equinox and Island Expeditions before continuing armor and sample preparation. (Griffy 2026-03-10, [UGgnjvIRdms 00:25:35](https://youtu.be/UGgnjvIRdms?t=1535))
- The first dream requires twenty distinct greenstacks. (Griffy 2026-03-10, [UGgnjvIRdms 00:29:42](https://youtu.be/UGgnjvIRdms?t=1782))
- Push waves ahead for worship points and hold enemies while damage ramps; clearing the relevant wave resets the bonus. (Griffy 2026-03-10, [UGgnjvIRdms 00:32:14](https://youtu.be/UGgnjvIRdms?t=1934))
- Liquid Investment and Slow Roast Wiz are two major reasons to unlock Equinox early. (Griffy 2026-03-10, [UGgnjvIRdms 00:32:46](https://youtu.be/UGgnjvIRdms?t=1966))
- Check Equinox periodically and upgrade Dreams while later skill resources unlock for equipment crafting. (Griffy 2026-03-10, [UGgnjvIRdms 00:33:16](https://youtu.be/UGgnjvIRdms?t=1996))
- Ignore the summoning boss stone until World Six. (Griffy 2026-03-10, [UGgnjvIRdms 00:32:46](https://youtu.be/UGgnjvIRdms?t=1966))
- Completing dreams unlocks additional Equinox upgrades. (Griffy 2026-03-10, [UGgnjvIRdms 00:30:12](https://youtu.be/UGgnjvIRdms?t=1812))
- Each full bar permits one upgrade level so unlock Equinox early even before completing its first challenge. (Griffy 2026-03-10, [UGgnjvIRdms 00:30:42](https://youtu.be/UGgnjvIRdms?t=1842))
- Upgrading Equinox Dreams opens more clouds and challenge opportunities. (Griffy 2026-03-10, [UGgnjvIRdms 00:30:42](https://youtu.be/UGgnjvIRdms?t=1842))
- Liquid Investment turns overflowing liquids into capacity and rate upgrades instead of wasting capped generation. (Griffy 2026-03-10, [UGgnjvIRdms 00:31:12](https://youtu.be/UGgnjvIRdms?t=1872))
- Slow Roast Wiz increases tower damage while the current wave remains undefeated. (Griffy 2026-03-10, [UGgnjvIRdms 00:31:44](https://youtu.be/UGgnjvIRdms?t=1904))
- Farm the mirror near Bloodbones and hold it to enter Equinox Valley then unlock dreams for map access. (Griffy 2026-03-10, [UGgnjvIRdms 00:29:10](https://youtu.be/UGgnjvIRdms?t=1750))
- Equinox is one of the largest time gates in the game. (Griffy 2026-01-29, [Rr5KiEflTWE 00:23:28](https://youtu.be/Rr5KiEflTWE?t=1408))
- Equinox ballot multiplicatively boosts bar fill rate. (Griffy 2026-01-29, [Rr5KiEflTWE 00:22:57](https://youtu.be/Rr5KiEflTWE?t=1377))
- Equinox Symbols provides many extra talent levels. (Griffy 2026-01-29, [Rr5KiEflTWE 00:23:28](https://youtu.be/Rr5KiEflTWE?t=1408))
- Metal Detector enables large golden nugget gains. (Griffy 2026-01-29, [Rr5KiEflTWE 00:23:59](https://youtu.be/Rr5KiEflTWE?t=1439))
- Matching Scims provides multiplicative damage. (Griffy 2026-01-29, [Rr5KiEflTWE 00:23:28](https://youtu.be/Rr5KiEflTWE?t=1408))
- Slow Roast Wiz makes higher waves possible. (Griffy 2026-01-29, [Rr5KiEflTWE 00:23:28](https://youtu.be/Rr5KiEflTWE?t=1408))
- Each world has a major side system from owl through the hole. (Griffy 2026-01-15, [gPQrOK53BDI 00:03:33](https://youtu.be/gPQrOK53BDI?t=213))
### 2025
- Build needs the slow roast wisdom bonus in Equinox so tower damage scales up over time (Nocturne 2025-09-08, [n4FfhencDKc 00:00:00](https://youtu.be/n4FfhencDKc?t=0))
- Always summon 10 waves at a time to get the biggest benefit from the Equinox Slow Roast Whiz bonus. (Nocturne 2025-06-16, [1yxTlQCYrug 00:01:34](https://youtu.be/1yxTlQCYrug?t=94))
- Guide beats Citric Conflict wave 200 in tower defense using a specific tower build. (Nocturne 2025-06-16, [1yxTlQCYrug 00:00:00](https://youtu.be/1yxTlQCYrug?t=0))
- Build requires the Slow Roast Whiz Equinox bonus so damage scales up over time. (Nocturne 2025-06-16, [1yxTlQCYrug 00:00:00](https://youtu.be/1yxTlQCYrug?t=0))
- Cap and rate upgrades matter because they increase both liquid capacity and speed. (Griffy 2025-06-07, [yCkTzQzeLn8 00:04:05](https://youtu.be/yCkTzQzeLn8?t=245))
- Rush Equinox upgrade liquid investment in world 3; at max level 11 99% of excess liquid goes into cap and rate upgrades. (Griffy 2025-06-07, [yCkTzQzeLn8 00:04:05](https://youtu.be/yCkTzQzeLn8?t=245))
- Wave 200 build needs the Slow Roast Whiz Equinox bonus so damage scales up over time (Nocturne 2025-06-01, [uI3PMdXxVdc 00:00:00](https://youtu.be/uI3PMdXxVdc?t=0))
- Build requires the Slow Roast Wisdom Equinox bonus so tower damage scales up over time (Nocturne 2025-05-09, [XBjbgKVKiDs 00:00:00](https://youtu.be/XBjbgKVKiDs?t=0))
- Guide is usable by anyone who has the Equinox bonus unlocked (Nocturne 2025-05-09, [XBjbgKVKiDs 00:00:31](https://youtu.be/XBjbgKVKiDs?t=31))
- Equinox faux jewels at level 21 give 105% drop rate and could reach 180% at level 36 and may reach 200% with summoning bonuses (Nocturne 2025-04-27, [mpiBSlozwp0 00:21:36](https://youtu.be/mpiBSlozwp0?t=1296))
- Build needs the slow roast wisdom bonus in Equinox so damage scales up over time (Nocturne 2025-04-18, [r4bpnJm2nE8 00:00:00](https://youtu.be/r4bpnJm2nE8?t=0))
- Always fight 10 waves at a time because Equinox damage stacking resets each time you summon a wave (Nocturne 2025-04-18, [r4bpnJm2nE8 00:01:31](https://youtu.be/r4bpnJm2nE8?t=91))
- The build needs the Slow Roast Whiz bonus in Equinox so damage scales up over time in tower defense. (Nocturne 2025-03-29, [XtA20qzDgs0 00:00:00](https://youtu.be/XtA20qzDgs0?t=0))
- Unlock the Equinox as soon as you can; it makes your journey much smoother since it is time gated. (Griffy 2025-03-07, [LSpilc7jenU 00:09:09](https://youtu.be/LSpilc7jenU?t=549))
- Go to blood bones two maps from crossroads at Cstashes; it can drop a mirror which when consumed takes you to the Equinox. (Griffy 2025-03-07, [LSpilc7jenU 00:09:39](https://youtu.be/LSpilc7jenU?t=579))
- Equinox has special material and challenges with insanely strong unlocks that make some mechanics ridiculously easy. (Griffy 2025-03-07, [LSpilc7jenU 00:09:39](https://youtu.be/LSpilc7jenU?t=579))
### 2024
- Equinox ring is the only useful premium ring giving 10% all stats; minor if you lack it (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:05:06](https://youtu.be/H_KxJ0Mzv7w?t=306))
- Dreamer damage gives more damage per completed equinox cloud (Nocturne 2024-10-08, [H_KxJ0Mzv7w 00:16:47](https://youtu.be/H_KxJ0Mzv7w?t=1007))
- Slow Roast Wiz from Equinox clouds must be unlocked and upgraded for this wave 200 Goblin Gorefest build; it gives a stacking damage buff the longer waves last (Nocturne 2024-08-23, [3lWD5H7s41M 00:00:00](https://youtu.be/3lWD5H7s41M?t=0))
- Equinox Dreamer ring is best in slot premium chat ring; strongly suggested; S tier (Griffy 2024-05-11, [9svD4Cjleu4 00:04:02](https://youtu.be/9svD4Cjleu4?t=242))
- Equinox Dreamer pack: 4500 gems; +50% Equinox bar fill; 1.20x class XP; Equinox premium chat ring 10% all stat; $20 (Griffy 2024-05-11, [9svD4Cjleu4 00:03:31](https://youtu.be/9svD4Cjleu4?t=211))
- Equinox Dreamer class XP bonus is 20% multiplicative not additive so it is potent for all characters (Griffy 2024-05-11, [9svD4Cjleu4 00:03:31](https://youtu.be/9svD4Cjleu4?t=211))
- All bleach cauldrons now S tier because equinox and liquid investment changed; previously only one was S (Griffy 2024-04-27, [25bteJumfjg 00:03:04](https://youtu.be/25bteJumfjg?t=184))
- Lava sprouts add +1 sprout slot; six for 2910 gems; at least one is required to finish equinox (Griffy 2024-04-27, [25bteJumfjg 00:26:40](https://youtu.be/25bteJumfjg?t=1600))
- Liquid vestment is huge: liquid over cap is 99% invested back into liquid cauldron levels automatically (Nocturne 2024-02-16, [mV9FYO8jR10 00:20:56](https://youtu.be/mV9FYO8jR10?t=1256))
- Upgrade faux jewels for up to 80% more drop rate (Nocturne 2024-02-16, [mV9FYO8jR10 00:21:58](https://youtu.be/mV9FYO8jR10?t=1318))
- Upgrade capacity; his max cap went from 609 to 6098 with a few upgrades (Nocturne 2024-02-16, [mV9FYO8jR10 00:21:27](https://youtu.be/mV9FYO8jR10?t=1287))
- Equinox buffs level liquid cauldron cap and rate to ridiculous levels and keep scaling the longer you run the build (Nocturne 2024-02-16, [mV9FYO8jR10 00:00:31](https://youtu.be/mV9FYO8jR10?t=31))
- Example needing 186k to level while having 3 million in excess gives many cauldron levels across all cauldrons (Nocturne 2024-02-16, [mV9FYO8jR10 00:21:27](https://youtu.be/mV9FYO8jR10?t=1287))
- Rate upgrades go 166 to 169 and keep scaling so more liquid per hour for more levels (Nocturne 2024-02-16, [mV9FYO8jR10 00:21:27](https://youtu.be/mV9FYO8jR10?t=1287))
- Faux Jewels equinox upgrade in the blood bones map gives 105% at max; a later game upgrade not unlocked right away. (Griffy 2024-01-13, [dPTRn1jxMP0 00:04:04](https://youtu.be/dPTRn1jxMP0?t=244))
### 2023
- On arrival there is only an NPC; interacting opens the Equinox UI. (Griffy 2023-10-12, [15ho7-MpZHA 00:00:00](https://youtu.be/15ho7-MpZHA?t=0))
- Use first upgrade to unlock Equinox dream, which starts dream challenges that each give specific bonuses. (Griffy 2023-10-12, [15ho7-MpZHA 00:00:30](https://youtu.be/15ho7-MpZHA?t=30))
- Liquid investment achieves lazy bubo; you want this upgrade. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:32](https://youtu.be/15ho7-MpZHA?t=152))
- You cannot AFK the Equinox map; max AFK time counts as 2 minutes even if you stay an hour. (Griffy 2023-10-12, [15ho7-MpZHA 00:01:30](https://youtu.be/15ho7-MpZHA?t=90))
- Blood Bones map past Dededated Rams: mobs drop Equinox mirror at 1 in 1000, a teleporter to the Equinox. (Griffy 2023-10-12, [15ho7-MpZHA 00:00:00](https://youtu.be/15ho7-MpZHA?t=0))
- Instead active farm it, do 2-minute claims, or take 3D prints from each of these materials. (Griffy 2023-10-12, [15ho7-MpZHA 00:01:30](https://youtu.be/15ho7-MpZHA?t=90))
- To see Equinox fill rate per hour, click no buffs and look at the Equinox; it shows on the right-hand side. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:02](https://youtu.be/15ho7-MpZHA?t=122))
- Lucky lad dream on beginner class: run lots of drop rate at Dread Lair spamming candy drops; took about 40 hours. (Griffy 2023-10-12, [15ho7-MpZHA 00:04:34](https://youtu.be/15ho7-MpZHA?t=274))
- Wave 130 in arena with only four pets: run team burger, refiller, pee pod and looter; super easy. (Griffy 2023-10-12, [15ho7-MpZHA 00:05:05](https://youtu.be/15ho7-MpZHA?t=305))
- Buy Bob Joe Pickles every day: needs vial level two, one per day, 100 required, so a 100 day wait. (Griffy 2023-10-12, [15ho7-MpZHA 00:05:36](https://youtu.be/15ho7-MpZHA?t=336))
- Other strats needed about 100k pet power minimum; this team did it with 50k pet power on auto. (Griffy 2023-10-12, [15ho7-MpZHA 00:05:05](https://youtu.be/15ho7-MpZHA?t=305))
- Dream challenges get very hard; he only reached about 21 dreams. (Griffy 2023-10-12, [15ho7-MpZHA 00:04:03](https://youtu.be/15ho7-MpZHA?t=243))
- After resources, go toward liquid investment if you're a strong bubo enjoyer. (Griffy 2023-10-12, [15ho7-MpZHA 00:04:03](https://youtu.be/15ho7-MpZHA?t=243))
- When the Equinox bar is full you spend it for one upgrade; each upgrade raises the amount needed for the next. (Griffy 2023-10-12, [15ho7-MpZHA 00:00:30](https://youtu.be/15ho7-MpZHA?t=30))
- Liquid investment sends percent of liquid overflow into cap and rate upgrades; level 11 gives 99% of overflow. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:32](https://youtu.be/15ho7-MpZHA?t=152))
- Works like eclipse skulls but multiplies on top of eclipse skulls; absolutely juiced. (Griffy 2023-10-12, [15ho7-MpZHA 00:03:03](https://youtu.be/15ho7-MpZHA?t=183))
- Laboratory fuse gives more pixel connection range; he calls it the lamest upgrade. (Griffy 2023-10-12, [15ho7-MpZHA 00:03:33](https://youtu.be/15ho7-MpZHA?t=213))
- Dream one requires greenstacking 20 different items; reward is the next Equinox upgrade. (Griffy 2023-10-12, [15ho7-MpZHA 00:00:30](https://youtu.be/15ho7-MpZHA?t=30))
- Willow Sippy vial gives percent faster sigil charge rate. (Griffy 2023-10-12, [15ho7-MpZHA 00:01:00](https://youtu.be/15ho7-MpZHA?t=60))
- Dreamy Drink vial gives shrine charge rate. (Griffy 2023-10-12, [15ho7-MpZHA 00:01:30](https://youtu.be/15ho7-MpZHA?t=90))
- Shades of Kay adds a choice to Kilroy run, upgradable up to three times. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:02](https://youtu.be/15ho7-MpZHA?t=122))
- First Shades of Kay upgrade gives faster Kilroy respawns. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:02](https://youtu.be/15ho7-MpZHA?t=122))
- Second Shades of Kay upgrade gives increased dungeon drops. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:02](https://youtu.be/15ho7-MpZHA?t=122))
- Third Shades of Kay upgrade gives a chance at white pearls, which are for XP. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:32](https://youtu.be/15ho7-MpZHA?t=152))
- Matching Skimps gives total damage percent at a multiplicative level. (Griffy 2023-10-12, [15ho7-MpZHA 00:02:32](https://youtu.be/15ho7-MpZHA?t=152))
- Slow roast wiz gives percent damage to wizard towers in tower defense, increasing every second until wave is defeated, starting after 10 seconds. (Griffy 2023-10-12, [15ho7-MpZHA 00:03:03](https://youtu.be/15ho7-MpZHA?t=183))
- Metal detector gives percent nugget size increase for every failed nugget that isn't your personal best. (Griffy 2023-10-12, [15ho7-MpZHA 00:03:33](https://youtu.be/15ho7-MpZHA?t=213))
- Box jewels gives percent drop rate; he can reach about 55% drop rate after the new upgrade. (Griffy 2023-10-12, [15ho7-MpZHA 00:04:03](https://youtu.be/15ho7-MpZHA?t=243))
- Put first four upgrades into Equinox resources and get all ASAP because they unlock new vials for mining, chopping, fishing, catching. (Griffy 2023-10-12, [15ho7-MpZHA 00:01:00](https://youtu.be/15ho7-MpZHA?t=60))
- Marble Mocha (mining vial) gives faster Equinox bar fill rate; a necessity, get it as high as possible ASAP. (Griffy 2023-10-12, [15ho7-MpZHA 00:01:00](https://youtu.be/15ho7-MpZHA?t=60))
- Put one point in dream cloud (two if really needed) and first four points into Equinox resources for vials. (Griffy 2023-10-12, [15ho7-MpZHA 00:04:03](https://youtu.be/15ho7-MpZHA?t=243))
<!-- CLAIMS:END -->
