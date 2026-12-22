---
name: minehead
guide_written: 2026-12-22
description: Minehead: state, how it works, links, plan, today
---
# Minehead

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/minehead (guide L170)
- AutoReview: none (AutoReview does not rate it)
- Planner: model/w7minis.py
- Creator rows: 120
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 5 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder
goal: "Beat more Minehead opponents (9/32, next Threadhead) for its bonuses, 3 tries daily"
coverage: partial   # audit 2026-11-28: no creator push order; Pulse 2026-11-12 rates it low ("only if you care")
ladder:
  - {tier: 1, target: "3 daily tries used every day", source: "my_read (Toolbox", date: "2026-11-28"}
  - {tier: 2, target: "Final-life damage all in (A tier, Pulse 2026-09-02) to beat Threadhead", source: "Pulse", date: "2026-09-02"}
  - {tier: 3, target: "Extra Lives 1/7, Grid Expansion 4/16, Golden Tiles 1/16", source: "my_read (Toolbox", date: "2026-11-28"}
objective: {rung: 2, now: "9 beaten, best hit 2.85K, 1.18K currency at 103/hr", target: "Threadhead", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "tries left, currency vs cheapest damage upgrade"}
buffs: []
triggers:
  - {when: "an opponent falls", then: "note its bonus; re-check next opponent's HP"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Use 3 tries; spend currency on Base Damage I/Mega Damage I (cheapest damage)", stat: "minehead dmg", gain_pct: null, unblocks: [], source: "Pulse 2026-09-02 oRTdKQdYJv0 26:01", active_min: 5, wait_hr: null, cost: "137-172", urgent: false}
# Owner = W7 minigames owner (Zack 2026-11-27). GAP: no Griffy guidance for Minehead; opponent HP not in parser; Pulse says rest of J6 points not worth it now
# audit: Pulse 2026-11-12 6sAjlzBW2sk 00:14:21 minehead upgrades only if you care; 2026-11-07 pj3l9w3oOp8 00:10:12 its damage buff is small vs boost food. gap: no creator upgrade order.
```
<!-- GOAL:END -->

## How it works
- Only the last life's damage matters, because of Final Round Fury (Pulse 4_8-Ft_wMVE).

## What matters at each stage
- Buy: Final Round Fury, Grid Expansion, Numbahs, then Base Damage II (Pulse 4_8-Ft_wMVE, WBhBkFer4bc 00:15:56). First doubler: Miney Farmey (00:13:21).
- Play: additive tiles on early lives, golden tiles on the last, keep attacking to reset the reveal button until it shows 4+ mines.

## What to skip
- Doubling golden tiles or Better Numbers. Mega Damage II and III until income is very high.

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
# Save 20261220T1548: 10 of 32 opponents beaten (Threadhead beaten; next Clownhead, max HP 154K); best hit 34.1K; tries left 3 of 3 at save time; 15.5K currency at 602/hr; Final Round Fury 4, Extra Lives 1/7, Grid Expansion 4/16, Golden Tiles 1/16
# No creator push order (GOAL audit: Pulse 2026-11-12 says upgrades only if you care); r3 levels shown as now/max, no targets set
# FLAGS for spec review (ladder not changed): r2 passed (Threadhead beaten); objective stale (10 beaten, best hit 34.1K; ladder says 9 / 2.85K / 1.18K currency); r1 can't be checked from one save (tries left is a point-in-time read)
stages:
  - {stage: "Early W7", label: "3 daily tries used every day", note: "Ladder r1", source: "my_read (Toolbox)", date: "2026-11-28",
     drivers: [{name: "Daily tries left", data: "account.minehead.dailyTriesLeft"}, {name: "Daily tries max", data: "account.minehead.dailyTriesMax"}]}
  - {stage: "Mid W7", label: "Final-life damage all in (A tier) to beat Threadhead", note: "Ladder r2; spend currency on Base Damage I / Mega Damage I, cheapest damage (Pulse 2026-09-02)", source: "Pulse", date: "2026-09-02",
     drivers: [{name: "Threadhead beaten", data: "account.minehead.opponents.9.beaten", target: true}, {name: "Opponents beaten", data: "account.minehead.opponentsBeat"}, {name: "Best hit", data: "account.minehead.bestHit"}, {name: "Final Round Fury level", data: "account.minehead.upgrades.11.level"}]}
  - {stage: "Late W7", label: "Extra Lives 1/7, Grid Expansion 4/16, Golden Tiles 1/16", note: "Ladder r3", source: "my_read (Toolbox)", date: "2026-11-28",
     drivers: [{name: "Extra Lives level (max 7)", data: "account.minehead.upgrades.6.level"}, {name: "Grid Expansion level (max 16)", data: "account.minehead.upgrades.2.level"}, {name: "Golden Tiles level (max 16)", data: "account.minehead.upgrades.8.level"}, {name: "Minehead currency", data: "account.minehead.mineCurrency"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (150, newest first)
### 2026
- 10x farming sticker find chance and 2x currency for sushi, minehead, and jelly operator. (Pulse 2026-12-19, [OdkqPy1Rxqw 0:0](https://youtu.be/OdkqPy1Rxqw?t=0))
- Early lives on a board: just click around hunting additive bonuses; the real damage comes on the final life. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- On final life use the legal cheating button to fish for as many hits as possible to reveal mines on the field. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Aim for four or more reveals per legal cheating press; attacking without dealing damage resets the button so you can re-fish. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Place flags like Minesweeper in separate non-overlapping areas so you avoid ambiguity over which flag a count came from; going near a golden tile is acceptable. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Don't chase golden tiles until the final round so the legal cheating button lands on a field with many golden squares. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Base damage is really good and the bread and butter of the mechanic. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Mega damage is a strong multiplier; balance it with base damage 2. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Extra lives are good to pick up as they come but less important than numbers and crit expansion. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Golden tiles are not worth doubling and lower priority since strategy revolves around the final life; they are still not bad. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Big hit combos are a solid increase and help the final-life strategy. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Final round fury is what the meta revolves around: damage multiplier on last life stacks with all other multipliers; put the lion's share of points here without gutting other progress. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Triple crown hunter is a big deal but unreliable; you hope for RNG on the final round for one or two triggers whose multipliers combine. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Crown craze is good because it increases the chance of getting crowns you are fishing for. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Classic flags work like Minesweeper showing depth charges around the flag; very expensive but really good. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Second run: don't chase golden tiles hoping they arrive on last life; throw away lives hunting additives. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- More than four reveals from the cheating button is pretty good RNG. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- With multiple Minehead runs per day rapidly chew up attempts to find good RNG. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Final Round Fury drives the whole meta; only your last life's damage matters. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Use early lives to fish for additive tiles and skip golden tiles until the last life. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- On the last life, keep attacking to reset the reveal button until it shows four or more mines. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Place flags apart, over areas with nothing revealed, so readings do not overlap. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Currency upgrades are a prime double-up; they buy more than raw damage does. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Push Numbers and Better Numbers, but doubling them is only about 1.3x. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- It can be worth saving up for the next Grid Expansion. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Two or three points in Awesome Additives is enough. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- After revealing mines first click all the safe tiles you know have no bomb. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Numbers is one of the primary ways to drive up damage by effectively increasing your multi-four damage. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Keep base damage 1 and about a third of base damage 2 level; base damage 2 is very good and a good double target. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Boom blocker is good; pick up the first one but the next one is far away (a couple centuries). (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Multiplier madness can't be doubled but doubling more multis raises odds of bigger multipliers that stack with final round fury. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Always adding gives the ability to get more additive tiles; pretty good and worth a couple points. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Mega damage 2 is good but too expensive for most players; put a few points in while scaling other multipliers. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Base damage 3 has the same notes as mega damage 2: too expensive right now. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- When forced to continue on final life click on the best-odds flag area and compute explosion odds (e.g. 3 in 8 or 2 in 7). (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Mega damage 2 becomes a primary damage driver only with a bunch of currency such as a billion per hour. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Mega Damage two and three are too expensive until income is very high. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Do not double golden tiles. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Miner farmer 2 has the same notes as earlier upgrades: too expensive for now. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- El Chipo and mega damage 3 maybe good in future but too expensive now; mighty damage synergy same; one upgrade does nothing. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- The Minehead strategy is locked in and well figured out; it revolves around what he demonstrated; stronger players attack Mine Heads in queues. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Stacking blues matters but there is little RNG manipulation possible outside the final round. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- A negative one tile can appear; he had never gotten one himself before. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Better numbers raises the chance of rolling bigger tile numbers like 13-16 instead of 1-3. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Damage dealt in earlier lives doesn't matter; only the final round matters and nothing from Minehead or other mechanics has changed that. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Closer overtime block gives plus one block on last life reducing the number needed from the legal cheating button. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- A flag showing a number counts depth charges in the eight surrounding squares; a zero can still hide a charge under the flag itself. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Each legal cheating click has a 75% chance to not break so average reveals are about three or four. (Pulse 2026-11-28, [4_8-Ft_wMVE 0:0](https://youtu.be/4_8-Ft_wMVE?t=0))
- Minehead buff gives extra damage per weapon power but the large damage gain is definitely from boost food not minehead. (Pulse 2026-11-07, [pj3l9w3oOp8 00:10:12](https://youtu.be/pj3l9w3oOp8?t=612))
- Minehead mighty farmer (income) doubler should be your first; huge extra income. (Pulse 2026-10-21, [WBhBkFer4bc 00:13:21](https://youtu.be/WBhBkFer4bc?t=801))
- Base damage two is a shoe-in second because it scales harder than base damage one. (Pulse 2026-10-21, [WBhBkFer4bc 00:13:52](https://youtu.be/WBhBkFer4bc?t=832))
- Better numbers is only about 1.3x overall damage; people were baited; hold off if not yet bought. (Pulse 2026-10-21, [WBhBkFer4bc 00:13:52](https://youtu.be/WBhBkFer4bc?t=832))
- Even if a cheating button breaks you keep remaining uses; attack and go next for more on later runs. (Pulse 2026-10-21, [WBhBkFer4bc 00:16:56](https://youtu.be/WBhBkFer4bc?t=1016))
- Golden tiles are not good; extra lives only lengthen runs for additive bonuses and are not worth it. (Pulse 2026-10-21, [WBhBkFer4bc 00:17:27](https://youtu.be/WBhBkFer4bc?t=1047))
- More multi increases chance of higher multiplier tiles; monumental bonus. (Pulse 2026-10-21, [WBhBkFer4bc 00:14:23](https://youtu.be/WBhBkFer4bc?t=863))
- Final round fury is what the meta revolves around: reach the last life then uncover the board; combines with triple crown hunter and multipliers. (Pulse 2026-10-21, [WBhBkFer4bc 00:14:54](https://youtu.be/WBhBkFer4bc?t=894))
- He would rank final round fury ahead of more multi and tied second with base damage two. (Pulse 2026-10-21, [WBhBkFer4bc 00:15:26](https://youtu.be/WBhBkFer4bc?t=926))
- His ordering: mighty farmer first; final round fury and base damage two tied second; then more multi. (Pulse 2026-10-21, [WBhBkFer4bc 00:15:56](https://youtu.be/WBhBkFer4bc?t=956))
- Minehead doubles: Better Numbers, Base Damage 2, Big Hit Combos, Final Round Fury and the cheat button. (Griffy 2026-10-20, [twitch2906229533 00:23:00](https://youtu.be/twitch2906229533?t=1380))
- Guaranteed number upgrade is very big and if you get it to 14 it gives guaranteed 14s. (Griffy 2026-10-20, [twitch2906229533 00:23:18](https://youtu.be/twitch2906229533?t=1398))
- Base damage 2 is solid and big hit combos are very good. (Griffy 2026-10-20, [twitch2906229533 00:23:30](https://youtu.be/twitch2906229533?t=1410))
- Final round fury and the legal cheating button are very good. (Griffy 2026-10-20, [twitch2906229533 00:23:47](https://youtu.be/twitch2906229533?t=1427))
- He got a six piece that let him use six in a row without it breaking. (Griffy 2026-10-20, [twitch2906229533 00:23:47](https://youtu.be/twitch2906229533?t=1427))
- New white legend talent: 4x Mine Head currency gain and negative one depth charge, effectively three times for the entire upgrade. (Pulse 2026-10-19, [DiimMepKdIs 00:23:38](https://youtu.be/DiimMepKdIs?t=1418))
- Minehead legend talent gives 4x currency gains and the opponent gets minus one depth charge on 1/3/5 (minus three total); big progression surge. (Pulse 2026-10-18, [d5rlLej6x8U 00:13:44](https://youtu.be/d5rlLej6x8U?t=824))
- Better Numbers is up there for sure; screenshot showed only 14s and 15s (Pulse 2026-10-16, [wL0qRyP7GGU 00:04:06](https://youtu.be/wL0qRyP7GGU?t=246))
- Final Round Fury is a must-have because the entire meta game revolves around it (Pulse 2026-10-16, [wL0qRyP7GGU 00:04:37](https://youtu.be/wL0qRyP7GGU?t=277))
- Legal Cheating Button is probably bait because hitting all 10 uses in a row in the final round is unlikely (Pulse 2026-10-16, [wL0qRyP7GGU 00:05:08](https://youtu.be/wL0qRyP7GGU?t=308))
- Doesn't know the multipliers doubler well enough yet; hold off for now (Pulse 2026-10-16, [wL0qRyP7GGU 00:05:08](https://youtu.be/wL0qRyP7GGU?t=308))
- Research doublers cover minehead, sushi station and jelly operator. For minehead, numbers, grid expansion, better numbers and base damage one and two are strong. (Pulse 2026-10-14, [NlppEKJNCZM 00:21:53](https://youtu.be/NlppEKJNCZM?t=1313))
- Minehead strategy revolves around final round fury, so double that; doubling boom blocker would be great but some nodes can't be doubled. (Pulse 2026-10-14, [NlppEKJNCZM 00:21:53](https://youtu.be/NlppEKJNCZM?t=1313))
- Multipliers are stronger than additives, crowns are strong; later ones are too expensive even for players at 30 to 40 million per hour. (Pulse 2026-10-14, [NlppEKJNCZM 00:22:54](https://youtu.be/NlppEKJNCZM?t=1374))
- Possibly the double of currency for minehead; minehead still needs more income sources because prices scale too much. (Pulse 2026-10-14, [NlppEKJNCZM 00:11:45](https://youtu.be/NlppEKJNCZM?t=705))
- Bonuses give some minehead currency and boosted damage for more minehead. (Will309 2026-09-19, [c8UnU-fHMgQ 0:0](https://youtu.be/c8UnU-fHMgQ?t=0))
- Get one point into Boom Blocker; you will never get the second. (Pulse 2026-09-12, [3VlaPX_gLkA 00:19:59](https://youtu.be/3VlaPX_gLkA?t=1199))
- Triple Crown Hunter is meta defining so boosting odds of finding it is also good. (Pulse 2026-09-12, [3VlaPX_gLkA 00:20:29](https://youtu.be/3VlaPX_gLkA?t=1229))
- Legal Cheating Button is good; recommend getting it to three or four. (Pulse 2026-09-12, [3VlaPX_gLkA 00:20:29](https://youtu.be/3VlaPX_gLkA?t=1229))
- Go through all lives to the final life then click cheating button; toss flag on an empty grouping; click until shield breaks. (Pulse 2026-09-12, [3VlaPX_gLkA 00:22:32](https://youtu.be/3VlaPX_gLkA?t=1352))
- On final life hope for crown multiplier mechanic; keep clicking for as big a multiplier as possible then swing to beat the minehead. (Pulse 2026-09-12, [3VlaPX_gLkA 00:23:03](https://youtu.be/3VlaPX_gLkA?t=1383))
- Jackpot upgrade is terrible; he spent about a billion on it and it only finds three tiles; record-breaking jackpots buffs it. (Pulse 2026-09-12, [3VlaPX_gLkA 00:21:00](https://youtu.be/3VlaPX_gLkA?t=1260))
- Numbers matter a lot; grid expansion matters; base damage two and mega damage are good; mighty form and better numbers are strong. (Pulse 2026-09-12, [3VlaPX_gLkA 00:19:59](https://youtu.be/3VlaPX_gLkA?t=1199))
- Multiplier tiles are good and worth buying; more multis also worth it. (Pulse 2026-09-12, [3VlaPX_gLkA 00:20:29](https://youtu.be/3VlaPX_gLkA?t=1229))
- Clutch Overtime and Classic Flags are good; he wishes classic flags were cheaper. (Pulse 2026-09-12, [3VlaPX_gLkA 00:21:00](https://youtu.be/3VlaPX_gLkA?t=1260))
- Mega damage two  mighty farmer two and base damage three are too expensive. (Pulse 2026-09-12, [3VlaPX_gLkA 00:21:00](https://youtu.be/3VlaPX_gLkA?t=1260))
- Corvin has a minehead optimizer; he just clicks four and hopes; also needs the Equinox nightmare so clicks four there. (Pulse 2026-09-12, [3VlaPX_gLkA 00:22:02](https://youtu.be/3VlaPX_gLkA?t=1322))
- No more skill or tech in minehead; that's the whole strategy. (Pulse 2026-09-12, [3VlaPX_gLkA 00:23:33](https://youtu.be/3VlaPX_gLkA?t=1413))
- Gun toss is just okay; big hit combos important but not the most important. (Pulse 2026-09-12, [3VlaPX_gLkA 00:19:59](https://youtu.be/3VlaPX_gLkA?t=1199))
- Minehead is essentially pure RNG with little to explain; only buy order and click strategy matter. (Pulse 2026-09-12, [3VlaPX_gLkA 00:18:57](https://youtu.be/3VlaPX_gLkA?t=1137))
- Final Run Fury is what the entire minehead meta is based around. (Pulse 2026-09-12, [3VlaPX_gLkA 00:20:29](https://youtu.be/3VlaPX_gLkA?t=1229))
- New minehead gain from Summer Reading shrine for minehead damage and money plus four research nodes. (Pulse 2026-09-12, [3VlaPX_gLkA 00:21:31](https://youtu.be/3VlaPX_gLkA?t=1291))
- Task: deal 5k damage in a single round of Minehead charge; easy. (Pulse 2026-09-05, [bZKz9GZQm9A 00:07:10](https://youtu.be/bZKz9GZQm9A?t=430))
- Minehead currency gain gives 10% per level so maxing gives 100% extra. (Pulse 2026-09-05, [bZKz9GZQm9A 00:08:41](https://youtu.be/bZKz9GZQm9A?t=521))
- Research grid minehead is a lot; push to about 250 for another 40 points. (Pulse 2026-09-04, [ofuB4YV8gkM 00:26:49](https://youtu.be/ofuB4YV8gkM?t=1609))
- Risky strategy boosts mine head damage by a percent per talent revealed in a single turn; resets each turn. (Pulse 2026-09-02, [oRTdKQdYJv0 00:26:01](https://youtu.be/oRTdKQdYJv0?t=1561))
- Boomy Mine gives twenty-times spelunking power and double Minehead currency. (Griffy 2026-07-19, [8C9vFwK6bUg 00:31:46](https://youtu.be/8C9vFwK6bUg?t=1906))
- Reach Acorn Assault TD via World 1 tree: take the very bottom right portal then ropes all the way down. (Will309 2026-07-15, [XK1KjEfc2Bs 0:0](https://youtu.be/XK1KjEfc2Bs?t=0))
- Minehead tab gives a full minehead breakdown; to be covered in a Sushi Station video. (Will309 2026-04-21, [frOF25YN7No 0:0](https://youtu.be/frOF25YN7No?t=0))
- Tier 2 sushi bonus makes minehead upgrades 30% cheaper. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Later bonuses: Torii onigiri offering stem region multi, 1.5x minehead currency, another research point, 25% chance for ribbons to get T1 higher. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Mall has four artifacts: research points per tier, 1.5x minehead damage in depth charge minigame, more sushi bucks, and Enigma fragment (not implemented). (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- New super bit Less Charge puts one less mine in the minehead mini game. (Will309 2026-03-30, [diaa7S09AME 0:0](https://youtu.be/diaa7S09AME?t=0))
- Reveal one tile and attack to reset the board; unlimited attacks allow a slower low-risk approach. (Griffy 2026-02-21, [jvcxwsBebQI 00:04:05](https://youtu.be/jvcxwsBebQI?t=245))
- Find the research-unlocked minigame on the Minefield map. (Griffy 2026-02-21, [jvcxwsBebQI 00:04:35](https://youtu.be/jvcxwsBebQI?t=275))
- Progress Minehead until unlocking another magnifying glass for simultaneous observation research. (Griffy 2026-02-21, [jvcxwsBebQI 00:05:36](https://youtu.be/jvcxwsBebQI?t=336))
- Mr Minehead is a minigame unlocked through the research tree. (Griffy 2026-02-21, [jvcxwsBebQI 00:03:04](https://youtu.be/jvcxwsBebQI?t=184))
- Revealed tile values multiply the base attack damage against the mine. (Griffy 2026-02-21, [jvcxwsBebQI 00:03:35](https://youtu.be/jvcxwsBebQI?t=215))
- Clicking mines costs health and losing all health ends the attempt. (Griffy 2026-02-21, [jvcxwsBebQI 00:03:35](https://youtu.be/jvcxwsBebQI?t=215))
- Upgrades expand the grid and improve damage while providing account bonuses. (Griffy 2026-02-21, [jvcxwsBebQI 00:04:05](https://youtu.be/jvcxwsBebQI?t=245))
- Depth charges indicate how many mines are placed in the grid. (Griffy 2026-02-21, [jvcxwsBebQI 00:04:35](https://youtu.be/jvcxwsBebQI?t=275))
### 2025
- Once wave 200 starts level all Party Starters to 30 selecting trait B each time (Nocturne 2025-09-08, [n4FfhencDKc 00:05:15](https://youtu.be/n4FfhencDKc?t=315))
- When under 100 mobs left sell two end Kraken towers and place two more Party Starters at top leveled to 30 trait B (Nocturne 2025-09-08, [n4FfhencDKc 00:05:47](https://youtu.be/n4FfhencDKc?t=347))
- With last six to nine monsters sell a Frozone and four Krakens leaving three Krakens and one Frozone (Nocturne 2025-09-08, [n4FfhencDKc 00:06:18](https://youtu.be/n4FfhencDKc?t=378))
- Place two Stormaller towers on bottom platform next to Voidinator level to 25 selecting trait A (Nocturne 2025-09-08, [n4FfhencDKc 00:06:18](https://youtu.be/n4FfhencDKc?t=378))
- Place two more Stormallers on platform next to Frozone with same traits (Nocturne 2025-09-08, [n4FfhencDKc 00:06:18](https://youtu.be/n4FfhencDKc?t=378))
- If DPS gets monsters below 1900 trillion HP replace all Poisonic Elders with Stormallers using trait A (Nocturne 2025-09-08, [n4FfhencDKc 00:06:49](https://youtu.be/n4FfhencDKc?t=409))
- Let mobs in last wave kill the totem and do not forfeit or you lose hard-earned progress (Nocturne 2025-09-08, [n4FfhencDKc 00:07:20](https://youtu.be/n4FfhencDKc?t=440))
- Level party starters to 10 as soon as placed selecting trait A each time (Nocturne 2025-09-08, [n4FfhencDKc 00:01:35](https://youtu.be/n4FfhencDKc?t=95))
- Around wave 120-130 finish defensive line: summon four more Krakens then a Frozone then two more Krakens (Nocturne 2025-09-08, [n4FfhencDKc 00:03:40](https://youtu.be/n4FfhencDKc?t=220))
- Level new defensive towers to 20 using the same traits as before (Nocturne 2025-09-08, [n4FfhencDKc 00:04:10](https://youtu.be/n4FfhencDKc?t=250))
- Around wave 150 start leveling towers to 25 beginning with Party Starters selecting trait B (Nocturne 2025-09-08, [n4FfhencDKc 00:04:10](https://youtu.be/n4FfhencDKc?t=250))
- Around wave 170-180 use the hunter stop right there talent to stop mobs slipping through (Nocturne 2025-09-08, [n4FfhencDKc 00:04:40](https://youtu.be/n4FfhencDKc?t=280))
- Last two Kraken towers are very expensive so can wait until later waves (Nocturne 2025-09-08, [n4FfhencDKc 00:03:40](https://youtu.be/n4FfhencDKc?t=220))
- Use stop right there talent to prevent mistakes during high enemy count waves (Nocturne 2025-09-08, [n4FfhencDKc 00:00:32](https://youtu.be/n4FfhencDKc?t=32))
- After clicking summon run to first green platform and place two temporary towers on the right side (Nocturne 2025-09-08, [n4FfhencDKc 00:00:32](https://youtu.be/n4FfhencDKc?t=32))
- Place a Voidinator and a Poisonic Elder then delete the two temporary towers for proper spacing to maximize DPS (Nocturne 2025-09-08, [n4FfhencDKc 00:01:03](https://youtu.be/n4FfhencDKc?t=63))
- Run back to totem platform and summon three more Poisonic Elder towers (Nocturne 2025-09-08, [n4FfhencDKc 00:01:03](https://youtu.be/n4FfhencDKc?t=63))
- On platform left of totem summon a Stormaller and four Party Starter towers to complete initial offense (Nocturne 2025-09-08, [n4FfhencDKc 00:01:03](https://youtu.be/n4FfhencDKc?t=63))
- On middle platform right side summon three Kraken towers then one Frozone tower for enough defense to start leveling (Nocturne 2025-09-08, [n4FfhencDKc 00:01:35](https://youtu.be/n4FfhencDKc?t=95))
- Level Poisonic Elders to 10 selecting trait A then B including the tower at the bottom (Nocturne 2025-09-08, [n4FfhencDKc 00:01:35](https://youtu.be/n4FfhencDKc?t=95))
- Level Kraken towers selecting traits B then A and Frozone tower selecting trait A each time (Nocturne 2025-09-08, [n4FfhencDKc 00:02:20](https://youtu.be/n4FfhencDKc?t=140))
- Stormaller towers select trait B each time and Voidinator trait B each time (Nocturne 2025-09-08, [n4FfhencDKc 00:02:20](https://youtu.be/n4FfhencDKc?t=140))
- Next goal is all towers to level 15; Poisonic Elders Party Starters Frozone and Kraken select trait A at 15 (Nocturne 2025-09-08, [n4FfhencDKc 00:02:20](https://youtu.be/n4FfhencDKc?t=140))
- Stormaller and Voidinator select trait B at level 15 (Nocturne 2025-09-08, [n4FfhencDKc 00:03:07](https://youtu.be/n4FfhencDKc?t=187))
- After all level 15 level everything to 20; Poisonic Elders select trait B for AB layout (Nocturne 2025-09-08, [n4FfhencDKc 00:03:07](https://youtu.be/n4FfhencDKc?t=187))
- Party Starters keep selecting trait A for four trait A total (Nocturne 2025-09-08, [n4FfhencDKc 00:03:07](https://youtu.be/n4FfhencDKc?t=187))
- Krakens select trait A for layout B A A A and Frozone select trait A (Nocturne 2025-09-08, [n4FfhencDKc 00:03:07](https://youtu.be/n4FfhencDKc?t=187))
- Stormaller select trait B at 20 for four B traits total (Nocturne 2025-09-08, [n4FfhencDKc 00:03:40](https://youtu.be/n4FfhencDKc?t=220))
- Do not level the Voidinator past 15 unless you have a ton of spare points (Nocturne 2025-09-08, [n4FfhencDKc 00:03:40](https://youtu.be/n4FfhencDKc?t=220))
- At level 25 Poisonic Elders select trait B then Stormaller selects a fifth trait B (Nocturne 2025-09-08, [n4FfhencDKc 00:04:10](https://youtu.be/n4FfhencDKc?t=250))
- Kraken and Frozone select trait A at level 25 then wait until wave 180 (Nocturne 2025-09-08, [n4FfhencDKc 00:04:40](https://youtu.be/n4FfhencDKc?t=280))
- Next layout is for wave 180 or for when tower levels are high enough to clear wave 200 (Nocturne 2025-09-08, [n4FfhencDKc 00:05:15](https://youtu.be/n4FfhencDKc?t=315))
- Optionally use your Beast Master during the run for the stop right there attack talent (Nocturne 2025-09-08, [n4FfhencDKc 00:00:00](https://youtu.be/n4FfhencDKc?t=0))
- Wave 180 is harder than 190; 180 took about 2.5 hours while 190 took about 45 minutes (Nocturne 2025-09-08, [n4FfhencDKc 00:05:15](https://youtu.be/n4FfhencDKc?t=315))
- Number of waves completed varies with tower levels and construction or canoli bonus (Nocturne 2025-09-08, [n4FfhencDKc 00:00:32](https://youtu.be/n4FfhencDKc?t=32))
- Six B traits on each Party Starter is a big damage boost so do it as soon as possible (Nocturne 2025-09-08, [n4FfhencDKc 00:05:47](https://youtu.be/n4FfhencDKc?t=347))
- Time limit is 9999 seconds then wave 201 auto summons and overwhelms defenses without counting as completing 200 (Nocturne 2025-09-08, [n4FfhencDKc 00:06:49](https://youtu.be/n4FfhencDKc?t=409))
- He still had over 2500 trillion HP left at time limit so far from completing wave 200 (Nocturne 2025-09-08, [n4FfhencDKc 00:06:49](https://youtu.be/n4FfhencDKc?t=409))
- His stats are not high enough to clear wave 200 within the time limit (Nocturne 2025-09-08, [n4FfhencDKc 00:05:15](https://youtu.be/n4FfhencDKc?t=315))
- Fifth trait B on Stormaller gives 100% crit chance for all towers (Nocturne 2025-09-08, [n4FfhencDKc 00:04:10](https://youtu.be/n4FfhencDKc?t=250))
- He has completed wave 190 for his Breezy Soul needs (Nocturne 2025-09-08, [n4FfhencDKc 00:07:20](https://youtu.be/n4FfhencDKc?t=440))
<!-- CLAIMS:END -->
