---
name: gemshop
description: Gemshop: state, how it works, links, plan, today
---
# Gemshop

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistotle
- Toolbox: prem-currency/gem-shop (guide L222)
- AutoReview: Gem Shop
- Planner: model/shops.py
- Creator rows: 854
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder            # sample slots feed printer; caverns items feed Bish
goal: "Gems only on permanent multipliers: sample slots, Caverns conjuror/opal, card slots"
coverage: partial   # audit 2026-11-28: r2 Griffy conjuror pts optional; r3 Pulse invest opals; buy steps my_read
ladder:
  - {tier: 1, target: "Extra sample slot", source: "Griffy", date: "2026-10-28"}
  - {tier: 2, target: "Conjuror Pts (Caverns) 0 -> 1 -> 3 -> 6 -> 12", source: "Toolbox", date: "2026-11-27"}
  - {tier: 3, target: "Opal (Caverns) 0 -> 8 -> 20", source: "Toolbox", date: "2026-11-27"}
objective: {rung: 1, now: null, target: null, eta_days: null}   # gem balance + sample slot count need drill-in
check: {cadence: weekly, who: "Autistotle", look_at: "gem balance vs next ladder item price"}
buffs:
  - {source: "gems are a currency, no buffs; one line", world: 0, owned: null, now: null, next: null, owner: "Autistotle"}
triggers:
  - {when: "gems >= next rung price", then: "buy it, next rung"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy the next sample slot", stat: "print samples", gain_pct: null, unblocks: [printer], source: "Griffy", active_min: 1, wait_hr: null, cost: null, urgent: false}
# Skip: 6-star card offers (880 gems) too pricey for F2P (Griffy 2026-10-28)
# audit 2026-11-28: r2 Conjuror Pts: Griffy 2026-03-10 UGgnjvIRdms 00:09:42 (shop Conjuror points = optional cavern acceleration). Steps 1/3/6/12 = my read.
# audit 2026-11-28: r3 Opal: Pulse 2026-09-04 ofuB4YV8gkM 00:27:52 (invest in opals found, straight tome score). Steps 8/20 = my read.
# GAP: no creator buy count for gem-shop Conjuror points or opals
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
# T261 queue 96 stages block. Stage tag per row = my read (no creator names gem shop stages); rows from the approved GOAL ladder above
# Save 20261220T2226: 31,529 gems. The Toolbox systems export (snapshots/<save>/systems.json.gz, not model/data.py) shows More Sample Spaces 6 of 6, Conjuror Pts 12 of 12, Opal 0 of 60, Extra Card Slot 4 of 4
# model/data.py only has account.gemShopPurchases as a raw index list with no name map, so per-item drivers would be guesses; only r3 (the open rung) drives, on gem balance
# FLAGS for spec review (ladder not changed): r1 passed (sample spaces maxed), r2 passed (Conjuror Pts 12, the ladder's top step), both from the systems export; r3 Opal 0 of 20; objective null; per-item gem shop counts need a name map in data.py
stages:
  - {stage: "Early W6", label: "Extra sample slot", note: "Ladder r1; no data.py path for the count, no driver", source: "Griffy", date: "2026-10-28"}
  - {stage: "Mid W6", label: "Conjuror Pts (Caverns) 0 -> 1 -> 3 -> 6 -> 12", note: "Ladder r2; Griffy 2026-03-10 optional cavern speed-up; no data.py path for the count, no driver", source: "Griffy", date: "2026-03-10"}
  - {stage: "Early W7", label: "Opal (Caverns) 0 -> 8 -> 20", note: "Ladder r3; Pulse 2026-09-04 invest opals", source: "Pulse", date: "2026-09-04",
     drivers: [{name: "Gems", data: "account.currencies.gems"}]}
```
<!-- STAGES:END -->
