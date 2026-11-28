---
name: zenith_market
description: Zenith Market: state, how it works, links, plan, today
---
# Zenith Market

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autisticles
- Toolbox: world-7/zenith-market (guide L167)
- AutoReview: Zenith Market
- Planner: model/w7minis.py
- Creator rows: 39
- Findings: none
- Open gaps: 22: 1M of one statue for Zenith Market: active-day plan
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: feeder   # Zenith Clusters -> market upgrades across systems
goal: "Spend Zenith Clusters cheapest-high-value first; True Zen is the long push"
coverage: partial
ladder:
  - {tier: 1, target: "Cheap levels: Lamp Boost 6, True Zen 10, Double Cluster 15, Bubble Boost 15", source: "Pulse (cheap upgrades worthwhile)", date: "2026-11-15"}
  - {tier: 2, target: "Super Dupers Lv1 (50), then Kruk Bubbles Lv3 (74)", source: "Griffy (order = my read)", date: "2026-02-14"}   # Griffy 2025-11-28 fo2WwEKsty0 00:01:04 Super Dupers via market, get as much as you can; Griffy 2026-02-14 Ks4F_wrmVRA 00:06:49 Kruk levels 8 bubbles with Zenith upgrades; gap: order
  - {tier: 3, target: "True Zen toward 250 (Pulse pushes his very high)", source: "Pulse", date: "2026-11-15"}
now_path: "zenith.clusters"
objective: {rung: 1, now: "11 clusters; TRUE ZEN 8, DOUBLE CLUSTER 3, KRUK 2, LAMP 1, rest 0", target: "tier 1 buys", eta_days: null}
check: {cadence: daily, who: "Autisticles", look_at: "zenith.market costs vs clusters"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy Lamp Boost (6 clusters) now", stat: "Lamp bonus", gain_pct: null, unblocks: [], source: "Pulse 2026-11-15 hSzyEAfqjMM 00:14:16 (cheap upgrades)", active_min: 1, wait_hr: null, cost: "6 clusters", urgent: false}
  - {kind: multiplier, do: "Then True Zen Lv9 (10) and Double Cluster Lv4 (15) as clusters come in", stat: "Zenith statues / cluster drops", gain_pct: null, unblocks: [], source: "Pulse 2026-11-15", active_min: 1, wait_hr: null, cost: "10 / 15 clusters", urgent: false}
# Pulse 2026-10-20: Frogs is the best Zenith farming spot (Cat is already there overnight). Cluster income per day not in parser. Order between tier-1 rows is my read.
# Rule of thumb (Griffy 2026-04-23 kD7KZ5zX6Ss 00:47:22): Zenith + statues is "100% the strongest"; Zenith multiplies Pecunia and Dragon statue (Pulse 2026-08-02 GLO-nvn_VcU 00:02:33). See [[statues]].
# Lamp Boost: Pulse maxed it, 3x on lamp (Pulse 2026-08-28 NMXC6aFcceM 00:24:49).
# Farm spot: Frogs (Pulse 2026-10-20, newest). older: Beans W1 best for statues + clusters (Pulse 2026-09-23 dnZqHGimZd0 00:14:13; 2026-08-30 Ir7ewpBGhmo 00:12:52).
# Crystal Week shadow-nerfed 40x -> 6x, killed meta cluster farming (Pulse 2026-09-23 sVgWWP15yak 00:00:58). See [[crystal_spawn_chance]].
# Paid: Autumn Breeze pack (~$25) doubles statue drops + gold food, true multi (~10x F2P -> ~20x), "must buy" if paying (Pulse 2026-09-09 qJbJAPXIlTo 00:13:46). Pack name per transcript, verify.
# Fan (DigitalTQ 2026-04-02): cost formulas do not match parser (Kruk 144 vs 74, True Zen ~26 vs 10); parser costs stand.
# gap: buy order across tier 1/2 = my read (no creator order).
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
