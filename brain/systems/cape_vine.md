---
name: cape_vine
description: Cape Vine: state, how it works, links, plan, today
---
# Cape Vine

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistachio
- Toolbox: world-4/cape-vine (guide L115)
- AutoReview: Cape Vine
- Planner: model/capevine.py
- Creator rows: 27
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: multiplier   # vine multiplies deposited cape bonuses
goal: "Deposit every owned cape and put golden vines on the strongest capes"
coverage: partial
ladder:
  - {tier: 1, target: "Every non-pack cape deposited (15 now; pack/event capes = Zack's call)", source: "Pulse 2026-11-01 7EkdEAkWYng 00:00:55 + UcgdzLvBLMc 00:00:47; count AutoReview 2026-11-28", date: "2026-11-01"}
  - {tier: 2, target: "Golden vine on the strongest damage cape, drop multi second, Defence last", source: "Pulse 2026-11-01 UcgdzLvBLMc 00:02:10 + 00:02:54, 2026-11-05 UAOXC4FBJas 00:04:25; which owned cape = my read", date: "2026-11-05"}
  - {tier: 3, target: "More golden vines: Ask Cathy button, class level 1000", source: "Pulse 2026-11-01 7EkdEAkWYng 00:01:24 + 00:07:31 (+1 per 500 class levels after 1000 = DigitalTQ, fan)", date: "2026-11-01"}
objective: {rung: 1, now: "15/23 capes, 1 golden vine (on Radiant Amarok Backstabber, +11.5% Defence)", target: "every non-pack cape (8 undeposited look pack/event)", eta_days: null}
check: {cadence: weekly, who: "Autistachio", look_at: "capeVine capesUsed + golden vine placement"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Check Ask Cathy (top left) for free golden vines", stat: "golden vines", gain_pct: null, unblocks: [], source: "Pulse 2026-11-01 7EkdEAkWYng 00:01:04", active_min: 1, wait_hr: null, cost: null, urgent: false}
  - {kind: multiplier, do: "Move the golden vine off the Defence cape to the best damage or drop rate cape owned", stat: "damage/drop", gain_pct: null, unblocks: [emperor], source: "Pulse 2026-11-01 UcgdzLvBLMc 00:02:10 (damage first); which owned cape = my read", active_min: 1, wait_hr: null, cost: null, urgent: false}
# creator rule of thumb (Pulse 2026-11-01 7EkdEAkWYng 00:01:16 + 00:07:39): deposited capes give 20%, golden vine gives 100%, and the Cape Vine bonus multi scales every cape. Damage cape on the vine first.
# gap: WAITING CREATOR: which cape gets the golden vine (Batch 3 search).
# The 8 undeposited capes (Easter Egg Backpack, Giant Rose/Violet/Starflower, Dragonroll Mantlepiece, Beeg Egg, Bladed Rucksack, Lovely Balloon) look like event/pack capes; ownership not in parser. Paid packs are his call.
```
<!-- GOAL:END -->

## How it works (mechanics, multipliers, formulas; cite source)

## Links
- Feeds ->
- Fed by <-
- Uses (reserve-checked) :
- Unlocks / is gated by :

## Creator rule of thumb (Griffy > Pulse = Nocturne; newest wins)

## Plan
- Now:
- Next:
- Stop point (bottleneck / slow burn):
- Waiting on:

## Today (written by the decision layer each pull)

<!-- STAGES:START -->
```yaml
# T259 queue 96 stages block. Stage tag per row = my read (no creator names Cape Vine stages; AutoReview does not rate it here); rows from the approved GOAL ladder above
# Save 20261220T2226: 16 of 24 eligible capes on the vine (bonus multi 1.16x); 1 golden vine, on Radiant Amarok Backstabber (Defence, slot 0); next golden vine at class level 1000; the 8 not acquired are the same pack/event capes the GOAL lists
# FLAGS for spec review (ladder not changed): r1 count stale (15/23, now 16/24: one more cape deposited and one more eligible); r2 not met (golden vine still on the Defence cape that Pulse puts last); r3 open (next golden vine needs class level 1000)
stages:
  - {stage: "Early W7", label: "Every non-pack cape deposited (15 now; pack/event capes = Zack's call)", note: "Ladder r1", source: "Pulse", date: "2026-11-01",
     drivers: [{name: "Capes on the vine", data: "account.capeVine.totalCapes"}, {name: "Eligible capes", data: "account.capeVine.totalEligibleCapes"}, {name: "Vine bonus multi", data: "account.capeVine.bonusMulti"}]}
  - {stage: "Mid W7", label: "Golden vine on the strongest damage cape, drop multi second, Defence last", note: "Ladder r2; which owned cape = my read", source: "Pulse", date: "2026-11-05",
     drivers: [{name: "Golden slot cape", data: "account.capeVine.capesUsed.0.displayName"}, {name: "Golden slot cape bonus", data: "account.capeVine.capesUsed.0.UQ1txt"}, {name: "Golden slot is golden", data: "account.capeVine.capesUsed.0.golden"}]}
  - {stage: "Late W7", label: "More golden vines: Ask Cathy button, class level 1000", note: "Ladder r3; +1 per 500 class levels after 1000 is a fan source", source: "Pulse", date: "2026-11-01",
     drivers: [{name: "Golden vines", data: "account.capeVine.goldenVines"}, {name: "Class level for next golden vine", data: "account.capeVine.nextGoldenVineClassLevel"}]}
```
<!-- STAGES:END -->
