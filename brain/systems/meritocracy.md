---
name: meritocracy
description: Meritocracy: state, how it works, links, plan, today
---
# Meritocracy

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistotle
- Toolbox: world-2/vote-ballot (guide L86)
- AutoReview: Meritocracy
- Planner: model/shops.py
- Creator rows: 401
- Findings: none
- Checklist: [[ballot]] / [[meritocracy]]: pros and cons for him and for the server, never "vote X"
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A 2026-11-27: not approved, not in the pipeline -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: independent
goal: "Each week: pros/cons for him and for the server, never what to vote (Zack 2026-11-21)"
coverage: partial   # rung 1 = Zack process; rung 2 sourced (Griffy/Pulse); weekly options not in parser
ladder:
  - {tier: 1, target: "weekly vote read and weighed into that week's plan", source: "Zack", date: "2026-11-21"}
  - {tier: 2, target: "Raise meritocracy multi: Poppy pet (2x ballot + meritocracy), Puffer Blob pet (+25%), W7 map push to Demon Blob", source: "Griffy + Pulse", date: "2026-08-29"}   # Griffy 2026-07-19 8C9vFwK6bUg 00:38:47 + 2026-09-21 KHuU392EW-4 00:05:07 Poppy best token; Pulse 2026-08-29 Pxeb4iWgXr4 00:08:56 Puffer Blob 25% (older: Griffy 2026-07-19 00:14:29 says 50%); Griffy 2026-04-23 kD7KZ5zX6Ss 00:26:22 Demon Blob
objective: {rung: 1, now: "28 options, active shows 1.00x (no vote read)", target: null, eta_days: null}
check: {cadence: weekly, who: "Autistotle", look_at: "this week's options + which systems they hit"}
buffs:
  - {source: "timed weekly, one line", world: 7, owned: null, now: null, next: null, owner: "Autistotle"}
triggers:
  - {when: "a winning option boosts a goal system", then: "flag it on that system's owner card for the week"}
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Read the week's options, write pros/cons", stat: "weekly", gain_pct: null, unblocks: [], source: "Zack", active_min: 2, wait_hr: null, cost: null, urgent: false}
# GAP: no Toolbox page mapped, no planner; "1.00x active" may be a parser default, verify in game
# Rule of thumb: one of the strongest bonuses, it decides how you play the week (Griffy 2026-07-19 00:14:36); multi ~350%, some weeks = months/years of gains (Pulse 2026-08-29 00:09:07).
# Tips: trap XP snapshots at set time and survives the week change, set traps on XP weeks (Griffy 2026-01-29 Rr5KiEflTWE 00:12:43). Verify the bonus applies before time skips (Pulse 2026-08-26 COdTo4Ulrsc 00:11:25, Poppy fish bug). Meritocracy ballot option boosts Bonus Ballot (Pulse 2026-08-26 ol6_8MzZ4SA 00:00:41).
# Fan (DigitalTQ 2026-09-07): changes every Thursday.
# Pets (Poppy, Puffer Blob) live here as comments; companions system stays skipped.
# Griffy tier list 2026-02-14 Ks4F_wrmVRA (read 2026-11-28). Tier = Griffy + chat consensus. Pros/cons only, never a vote pick (Zack 2026-11-21).
# S  Statues multi: pro = print week (~95% of prints from statues, hits Dragon statue); "always pick". con = true multi vs additive unconfirmed (00:19:21)
# S  Killroy skull drop x5.3: pro = candy, balls, Killroy bonuses for everyone doing Killroy. con = only if you run Killroy (00:08:39)
# S  AFK items (<=48h claims on a masterclass): pro = no build-up, full value once unlocked (Griffy: 2,000 arcane rocks in a week). con = claim inside 48h (00:09:12)
# S  Masterclass resources (bones, dust, tachyons): pro = scales with MC multis. con = weak without them; swaps with AFK items by need (00:10:01)
# S  Skill XP: pro = all skills, Spelunking to 300; snapshot traps with nature XP. con = none named (00:17:42)
# S  Spelunking stamina regen: pro = depth, boss pushes, grand discoveries (main goal = Spelunking). con = Griffy argued it below Killroy (00:16:50)
# S/A Monument reward multi: pro = multiplies the chests. con = needs huge monument hours, bad Justice/Bravery runs; Griffy's own read = top A (00:05:32, 00:18:04)
# A  Crystal bombs: pro = Zenith farming. con = laggy, ~45 min sessions; bottom S if lag is fixed (00:02:19)
# A  Star signs (+ infinity + chip doubler): pro = golden food, mob respawn, AFK stats, carry cap. con = Sheriff bonus coverage unknown (00:18:56)
# A  Stamp max-level cost: pro = instant, no setup, big-quantity stamps. con = only matters when maxing stamps (00:16:12)
# A  Vials: pro = Equinox fill, cog speed, turtle vial. con = bonuses modest (00:20:00)
# A  Kattlekruk bubble levels: pro = main stat + linear bubbles snowball. con = main stat bubbles now diminish, stamp RNG; less for high bubbles (00:06:45)
# A  Orion + Poppy feather/fish rate: pro = ~200x, years of progress, feather/fish items. con = not Bubba; true multi unconfirmed (00:12:13)
# A  Ribbon count: pro = S tier without a peach ring ribbon. con = quantity not quality; less with T20 ribbons (00:13:18)
# A  Gaming bits (low A): pro = helps players still in superbits. con = less once in duperbits (00:01:43)
# B  Palette luck (top B): pro = many palette bonuses. con = chance not guaranteed, additive vs multi unknown (00:13:13)
# B  Shiny critters: pro = solid if you babysit 20 min traps. con = no snapshot, back to normal after the week (00:14:07)
# B  Sigils: pro = mob respawn / AFK, Sigil Syrup. con = small bonuses, needs a lot of sailing (00:14:37)
# B  Class XP (multi, mid/low B): pro = talent points. con = W7 levels give no damage/stats once legend points are in (00:04:05)
# B  Jade (below XP): pro = early mastery. con = capped by mastery 4-5, Windwalker covers jade (00:04:47)
# B  Worship TD points (bottom B): pro = tome, max waves. con = 8-16 h of TD, additive bonuses (00:20:45)
# C  Ballot bonus: pro = S if Ballot is Shrine XP the same week. con = needs both to line up; option not yet seen in rotation (00:00:29)
# C  Damage: pro = new players chasing tags. con = situational vs Ballot (00:03:35)
# C  Slab: pro = filler. con = mostly additive, needs most slab items (00:15:23)
# C  Snail mail double (bottom C): con = small amount of mail (00:07:56)
# F  Beryllium PO boxes: con = Post Office is easy, beginners only (00:01:10)
# F  Brain coral grind time: con = grind time fell off after W4, "garbage at any point" (00:02:48)
# gap: WAITING CREATOR: no meritocracy pick order (Batch 3 search).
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
# T262 queue 96 stages block. Stage tag per row = my read (no creator names meritocracy stages); rows from the approved GOAL ladder above
# Save 20261220T2226: meritocracy multi 1.75x (Pufferblob 50%, Legend Talent 20%, Clam Work 5%, Demonflesh 0, Poppy multiplier 1); this week's selected option = index 12 Feather/Fish rate (selected, not active yet)
# FLAGS for spec review (ladder not changed): objective stale ("1.00x", now 1.75x); r2 says Puffer Blob +25% (Pulse 2026-08-29) but the save reads 50% (matches older Griffy); r1 is a process step (pros/cons, never a vote pick)
stages:
  - {stage: "Early W7", label: "Weekly vote read and weighed", note: "Ladder r1: pros/cons only (Zack 2026-11-21)", source: "Zack", date: "2026-11-21",
     drivers: [{name: "Selected option index", data: "account.voteBallot.selectedMeritocracyBonus.index"}, {name: "Selected option active", data: "account.voteBallot.selectedMeritocracyBonus.active"}]}
  - {stage: "Mid W7", label: "Raise the multi: Poppy, Puffer Blob, Demon Blob map", note: "Ladder r2", source: "Griffy + Pulse", date: "2026-08-29",
     drivers: [{name: "Meritocracy multi", data: "account.voteBallot.meritocracyMult"}, {name: "Poppy", data: "account.voteBallot.meritocracyMultBreakdown.tree[name=Poppy Companion].value"}, {name: "Pufferblob %", data: "account.voteBallot.meritocracyMultBreakdown.tree.2.children[name=Companion (Pufferblob)].value"}, {name: "Demonflesh %", data: "account.voteBallot.meritocracyMultBreakdown.tree.2.children[name=Demonflesh].value"}]}
```
<!-- STAGES:END -->
