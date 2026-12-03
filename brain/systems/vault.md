---
name: vault
description: Vault: state, how it works, links, plan, today
---
# Vault

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistopher
- Toolbox: misc/upgrade-vault (guide L187)
- AutoReview: Upgrade Vault
- Planner: model/vault.py
- Creator rows: 107
- Findings: none
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 6 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Coins into the cheapest open vault rows that feed live goals (Kitchen Dream-mare, Bubba, Wicked Smart)"
coverage: sourced
ladder:
  - {tier: 1, target: "Kitchen Dream-mare 315 -> 327, Cooking Knowledge 400 -> 428", source: "Griffy + AutoReview", date: "2026-03-27"}
  - {tier: 2, target: "Glimbo VIP pass: +2 max vault level per trade (S tier)", source: "Pulse", date: "2026-10-21"}
  - {tier: 3, target: "Rest of open rows by AutoReview target (17 open, 73/90 maxed)", source: "AutoReview", date: "2026-11-28"}
now_path: "upgradeVault.totalUpgradeLevels"
objective: {rung: 1, now: "73/90 maxed, 10.1K total levels", target: "Kitchen Dream-mare 327", eta_days: null}
check: {cadence: daily, who: "Autistopher", look_at: "bank 1.62e33 coins vs cheapest open row (Topheavy Charms 3.47e30)"}
buffs:
  - {source: "Guild awnings +25 max level (A tier)", world: null, owned: null, now: null, next: null, owner: "Autistopher"}
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: multiplier, do: "Buy Kitchen Dream-mare, then cheapest open row the coins allow", stat: "meal speed", gain_pct: null, unblocks: [], source: "Griffy 2026-03-27 0qlwJ8Qm-4w 00:07:44", active_min: 3, wait_hr: null, cost: "1.22e32 coins", urgent: true}   # bank 1.62e33 covers it now
# GAP: guild awnings (Pulse event shop) not in parser; guild is level 1 with every guild bonus at 0 (separate finding)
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
