---
name: event_points_shop
description: Event Points Shop: state, how it works, links, plan, today
---
# Event Points Shop

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistotle
- Toolbox: misc/event-shop (guide L207)
- AutoReview: Event Shop
- Planner: NONE (nothing checks this yet)
- Creator rows: 0
- Findings: none
- Open gaps: 34: Science Fancy Pen: where it comes from (Jade shop?) and cost
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 10 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent   # Totle
goal: "Buy the permanent account boosts from the event shop each event, Glimmerwick Candles whenever offered"
coverage: partial
ladder:
  - {tier: 1, target: "Halloween Event 2026 finished (1.26K stars to finish)", source: "Toolbox (parser)", date: "2026-11-28"}
  - {tier: 2, target: "Off-rotation shop 14/56 -> more owned; Glimmerwick Candles when offered (0.1% nametag)", source: "Griffy", date: "2026-07-19"}
  - {tier: 3, target: "Event tiers 1/3 -> 3/3", source: "Toolbox (parser)", date: "2026-11-28"}
objective: {rung: 1, now: null, target: 1260, eta_days: null}   # stars earned not in parser
check: {cadence: daily, who: "Autistotle", look_at: "_zack.web.eventShop (stars, owned)"}
buffs: []
triggers:
  - {when: "event points cover the next off-rotation item", then: "Totle buys by rank"}
  - {when: "Glimmerwick Candles in shop", then: "buy first"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Rank the 42 unowned off-rotation items (Smiley Statue 1.30x statues, Golden Tome, Stamp Stack, Bubble Broth first, my read)", stat: "account boosts", gain_pct: null, unblocks: [], source: "my_read", active_min: 5, wait_hr: null, cost: null, urgent: false}
# gap: WAITING CREATOR: no Griffy/Pulse buy order beyond candles (web 2026-11-28: fan tier list only, gameslikefinder 2026-09-01).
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
# T261 queue 96 stages block. Stage tag per row = my read (no creator names event shop stages); rows from the approved GOAL ladder above
# Save 20261220T2226: current event Giftmas Event 2026, 975 stars to finish; tiers Regular 4/4, Blackmarket 2/4 (120 stars left), Forbidden Aisle 0/4 (855 left, locked by Blackmarket); off-rotation 15 of 61 owned; Smiley Statue (1.30x statues) not owned
# Off-rotation owned count has no single field, so r2 drives on the Smiley Statue flag (first pick in the GOAL task, my read there)
# FLAGS for spec review (ladder not changed): r1 names Halloween Event 2026, which ended 12-18, so the rung is stale (Giftmas now, 975 to finish); r2 count stale (14/56, now 15/61), Glimmerwick Candles not in the off-rotation list; r3 tiers 1/3 stale (now 6 of 12 bonuses across 3 tiers)
stages:
  - {stage: "Early W6", label: "Finish the current event (stars to finish -> 0)", note: "Ladder r1 (named Halloween 2026)", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Stars to finish current event", data: "account._zack.web.eventShop.starsToFinish", target: 0}]}
  - {stage: "Late W6", label: "Off-rotation shop: own more; Glimmerwick Candles when offered", note: "Ladder r2", source: "Griffy", date: "2026-07-19",
     drivers: [{name: "Smiley Statue owned", data: "account._zack.web.eventShop.offRotation[index=19].owned", target: true}]}
  - {stage: "Early W7", label: "Event tiers 1/3 -> 3/3", note: "Ladder r3", source: "Toolbox", date: "2026-11-28",
     drivers: [{name: "Regular tier owned", data: "account._zack.web.eventShop.tiers.0.owned", target: 4}, {name: "Blackmarket tier owned", data: "account._zack.web.eventShop.tiers.1.owned", target: 4}, {name: "Forbidden Aisle tier owned", data: "account._zack.web.eventShop.tiers.2.owned", target: 4}]}
```
<!-- STAGES:END -->
