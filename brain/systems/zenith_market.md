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
# gap: WAITING CREATOR: tier 1/2 buy order (Batch 3 search).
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
# T258 queue 96 stages block. Stage tag per row = my read (no creator names Zenith Market stages); rows from the approved GOAL ladder above
# Save 20261220T2226: 16 clusters; TRUE_ZEN 10 (next 13), KRUK_BUBBLES 2/5 (74), LAMP_BOOST 3 (9), DOUBLE_CLUSTER 21 (237), BUBBLE_BOOST 1 (23), SUPER_DUPERS 1 (86), MOST_GRANDIOSE..LUMILICIOUS 0 (250 to 10M); 29 of 32 statues are Zenith statues
# FLAGS for spec review (ladder not changed): r1 numbers read as cluster costs, not levels (the task line says "Lamp Boost (6 clusters)"), so r1 has no level target; drivers carry no target there. r2 Super Dupers Lv1 met; Kruk Lv3 not met (74 clusters vs 16). r3 True Zen max is 250 (x3). objective stale (now line says 11 clusters, TRUE ZEN 8). No rung for the 6 rows past Super Dupers (Most Grandiose 250 .. Lumilicious 10M) or the Pulse 2026-10-16 new row (Griffy 2026-08-29: bottom row = Kingdomercial, Royal Guardian resource gains)
stages:
  - {stage: "Early W7", label: "Cheap levels: Lamp Boost, True Zen, Double Cluster, Bubble Boost (cheapest high value first)", note: "Ladder r1; numbers in the ladder are cluster costs (my read), no level target", source: "Pulse", date: "2026-11-15",
     drivers: [{name: "Zenith Clusters on hand", data: "account.zenith.clusters"}, {name: "Lamp Boost level", data: "account.zenith.market[name=LAMP_BOOST].level"}, {name: "Double Cluster level", data: "account.zenith.market[name=DOUBLE_CLUSTER].level"}, {name: "Bubble Boost level", data: "account.zenith.market[name=BUBBLE_BOOST].level"}]}
  - {stage: "Mid W7", label: "Super Dupers Lv1 (50), then Kruk Bubbles Lv3 (74)", note: "Ladder r2; order my read", source: "Griffy", date: "2026-02-14",
     drivers: [{name: "Super Dupers level", data: "account.zenith.market[name=SUPER_DUPERS].level", target: 1}, {name: "Kruk Bubbles level", data: "account.zenith.market[name=KRUK_BUBBLES].level", target: 3}]}
  - {stage: "Late W7", label: "True Zen toward 250 (Pulse pushes his very high)", note: "Ladder r3; 250 = row max in the save", source: "Pulse", date: "2026-11-15",
     drivers: [{name: "True Zen level", data: "account.zenith.market[name=TRUE_ZEN].level", target: 250}]}
```
<!-- STAGES:END -->
