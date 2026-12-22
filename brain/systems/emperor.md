---
name: emperor
guide_written: 2026-12-22
description: Emperor: state, how it works, links, plan, today
---
# Emperor

<!-- AUTO:START (tools/build_brain.py rewrites this block) -->
- Owners: Autistocat
- Toolbox: world-6/emperor (guide L156)
- AutoReview: Emperor
- Planner: model/emperor.py
- Creator rows: 30
- Findings: none
- Open gaps: 28: Biggie Hours (babaHour) + King Doot (babaMummy): Baba Yaga line, Death Note 'Mini boss', 24h respawn (Toolbox monster data). Not on the Toolbox dashboard, no location in Toolbox wiki. Need: where/how they spawn, whether there's a reason to run them (Death Note rank, drops), then plan on Tastic. Zack: Tastic owns every world boss + Emperor; key-based bosses need tracking
<!-- AUTO:END -->

<!-- GOAL:START (per-system standard, docs/planners.md; read by build_brain + cards) -->
<!-- DRAFT Phase A batch 7 2026-11-28: not approved, not in the pipeline (replaces the auto draft) -->
```yaml
status: APPROVED   # Zack 2026-11-28
role: multiplier   # Emperor bonuses = real multis (bones, dust, tachyons, bits, drop rate)
goal: "Never waste Emperor attempts; push showdowns with an Arcane Cultist, big pushes in statue week"
coverage: sourced
ladder:
  - {tier: 1, target: "Use attempts before 11 cap (0 wasted)", source: "data", date: "2026-11-28"}
  - {tier: 2, target: "Showdown 78 (WW dust) -> 79 (+10% drop rate) -> 83 (AC tachyons) -> 85 (farming 20% cheaper)", source: "data", date: "2026-11-28"}
  - {tier: 3, target: "Big pushes in statue week with boost foods (Feasty + dragon statue multiply foods)", source: "Pulse", date: "2026-11-16"}
now_path: "emperor.highestEmperorShowdown"
objective: {rung: 2, now: "highest showdown 77, 2/11 attempts banked", target: 78, eta_days: null}
check: {cadence: daily, who: "Autistocat", look_at: "emperor attempts + highestEmperorShowdown"}
buffs: []
triggers: []
stall: {pulls_no_progress: 3, eta_over_days: 30}
tasks:
  - {kind: routine, do: "Emperor fights on Cat: stand on the small platform next to the boss and auto (skulls bounce)", stat: "showdown", gain_pct: null, unblocks: [compass, grimoire, tesseract], source: "Griffy 2026-08-03 ypb7kpQov30 00:05:36 + Pulse 2026-10-31 6JgdYbiEKus 00:14:18", active_min: 5, wait_hr: null, cost: "1 attempt", urgent: false}
  - {kind: routine, do: "Eat boost foods for the push (Cold Seekers, Midnight Cookies, Kebabs)", stat: "damage", gain_pct: null, unblocks: [], source: "Pulse 2026-10-31 6JgdYbiEKus 00:15:49", active_min: null, wait_hr: null, cost: null, urgent: false}
# Owner = Cat per jobs.yaml (Zack 2026-11-25); lookup header still says Autistastic (stale owner map). Profile memory said Zemo does Emperor; jobs.yaml is newer.
```
<!-- GOAL:END -->

## How it works
- Attempts: +1 a day, cap 11. Each showdown has about 1.5x the HP of the last. Cat went 86 to 94 with 7 attempts on Dec 20.

## What matters at each stage
- Only push in a Statues week (Pulse glvAam8Mol8 00:06:48, UcgdzLvBLMc 00:02:04). Arcane Cultist, not Divine Knight (Pulse 6JgdYbiEKus 00:12:45). Stand on the small platform and auto (00:14:18).
- The review reads the Meritocracy vote: Statues leading = hold, Statues live = use them all, cap close = use the overflow.

## What to skip
- Min-maxing around the spinning blades healing him (Pulse 6JgdYbiEKus 00:14:49).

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
# T261 queue 96 stages block. Stage tag per row = my read (no creator names Emperor stages); rows from the approved GOAL ladder above
# Save 20261220T2226: highest showdown 94; attempts 4 of 11 banked, 1 daily, noWasteAttempts 9; bonus multi 3.856
# FLAGS for spec review (ladder not changed): r2 passed (94, ladder tops out at 85); objective stale (77, 2/11); r3 has no save field for statue week, so it drives on showdown only
stages:
  - {stage: "Early W7", label: "Use attempts before the 11 cap (0 wasted)", note: "Ladder r1", source: "data", date: "2026-11-28",
     drivers: [{name: "Emperor attempts banked", data: "account.emperor.attempts"}, {name: "Emperor attempt cap", data: "account.emperor.maxAttempts"}]}
  - {stage: "Mid W7", label: "Showdown 78 (WW dust) -> 79 (+10% drop rate) -> 83 (AC tachyons) -> 85 (farming 20% cheaper)", note: "Ladder r2", source: "data", date: "2026-11-28",
     drivers: [{name: "Highest Emperor showdown", data: "account.emperor.highestEmperorShowdown", target: 85}]}
  - {stage: "Late W7", label: "Big pushes in statue week with boost foods (Feasty + dragon statue multiply foods)", note: "Ladder r3", source: "Pulse", date: "2026-11-16",
     drivers: [{name: "Highest Emperor showdown", data: "account.emperor.highestEmperorShowdown"}]}
```
<!-- STAGES:END -->

<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->
## Every creator claim (30, newest first)
**1 claims are newer than the guide above: recheck it.**
### No date (never beats a dated claim)
- Will eventually need Emperor Opals. (Griffy, [_nfvmtYPP8o 01:33:44](https://youtu.be/_nfvmtYPP8o?t=5624))
### 2026
- Emperor bonus is one of the biggest direct boosts to emperor and a sleeper mechanic; A tier (Pulse 2026-12-16, [hWKYgS0ALBk 0:0](https://youtu.be/hWKYgS0ALBk?t=0))
- Emperor bonuses arcade pick has many strong bonuses within it; A tier. (Pulse 2026-12-13, [8rWDeyiFR6A 0:0](https://youtu.be/8rWDeyiFR6A?t=0))
- Get demented emperor opals on every character; he is missing a lot. (Will309 2026-12-10, [0NVSqow7ohc 0:0](https://youtu.be/0NVSqow7ohc?t=0))
- He considers the next Emperor-showdown progress realistically possible only during statue week. (Pulse 2026-11-16, [glvAam8Mol8 00:06:48](https://youtu.be/glvAam8Mol8?t=408))
- The weapons pack's 6x bigger damage on a golden vine now rapidly increases gains, which matters for emperor pushing. (Pulse 2026-11-01, [UcgdzLvBLMc 00:02:04](https://youtu.be/UcgdzLvBLMc?t=124))
- Needs to redo his prince setup because the update gave an extra bit of gains. (Pulse 2026-11-01, [UcgdzLvBLMc 00:02:35](https://youtu.be/UcgdzLvBLMc?t=155))
- Damage only really matters for emperor pushing, which is only relevant in statue week; statue week has three days left. (Pulse 2026-11-01, [UcgdzLvBLMc 00:02:04](https://youtu.be/UcgdzLvBLMc?t=124))
- Stand on small platform next to boss and hit auto; auto attacks spawn skulls that bounce back and forth like a blender. (Pulse 2026-10-31, [6JgdYbiEKus 00:14:18](https://youtu.be/6JgdYbiEKus?t=858))
- Use skull and aura; aura heals on top platform from boss hits; skulls are highest DPS; nothing else to avoid weakening rotation. (Pulse 2026-10-31, [6JgdYbiEKus 00:13:47](https://youtu.be/6JgdYbiEKus?t=827))
- Just stand and auto even though spinning blades heal the boss; more DPS anyway than min-maxing. (Pulse 2026-10-31, [6JgdYbiEKus 00:14:49](https://youtu.be/6JgdYbiEKus?t=889))
- Pace to win robe or better robe wings add damage; most players run out of attempts before needing them. (Pulse 2026-10-31, [6JgdYbiEKus 00:15:19](https://youtu.be/6JgdYbiEKus?t=919))
- Talents on the second page give huge damage; get cards going and double DPS sources. (Pulse 2026-10-31, [6JgdYbiEKus 00:14:18](https://youtu.be/6JgdYbiEKus?t=858))
- Go to world 6 Emperor itself and set up damage setup there. (Pulse 2026-10-31, [6JgdYbiEKus 00:13:16](https://youtu.be/6JgdYbiEKus?t=796))
- Use AC not DK for emperor; DK cannot outscale AC even with extremely juiced refinery; the screenshot advice is outdated. (Pulse 2026-10-31, [6JgdYbiEKus 00:12:45](https://youtu.be/6JgdYbiEKus?t=765))
- Statue multiplier enables things like arcane cultist pushing deeper into emperor runs. (Pulse 2026-10-31, [6JgdYbiEKus 00:01:01](https://youtu.be/6JgdYbiEKus?t=61))
- Push emperor using the feasty statue damage buff during statue week. (Pulse 2026-10-28, [PWk2JH4H7MU 00:01:33](https://youtu.be/PWk2JH4H7MU?t=93))
- Emperor, the world 6 boss, gives extra drops of bones, dust and tachyon as a real multiplier, so getting into it is 100% worth it. (Pulse 2026-09-09, [qJbJAPXIlTo 00:09:51](https://youtu.be/qJbJAPXIlTo?t=591))
- Before merit starts: prep emperor of the world six boss. (Pulse 2026-09-09, [0XY_KZpRW6s 00:01:02](https://youtu.be/0XY_KZpRW6s?t=62))
- Craft the emperor set on your Royal Guardian; it gives a good amount of drop rate. Buff it with world 7 stones. (Pulse 2026-09-04, [ofuB4YV8gkM 00:11:50](https://youtu.be/ofuB4YV8gkM?t=710))
- Emperor Kabuto gives strength and significant drop rate; additive sources matter more once multipliers are applied. (Pulse 2026-09-04, [ofuB4YV8gkM 00:12:22](https://youtu.be/ofuB4YV8gkM?t=742))
- Research is a primary way to push damage for emperor in late endgame. (Pulse 2026-09-04, [ofuB4YV8gkM 00:18:37](https://youtu.be/ofuB4YV8gkM?t=1117))
- Skulls repeatedly bouncing on the upper platform make Arcane Cultist strong at farming Emperor. (Griffy 2026-08-03, [ypb7kpQov30 00:05:36](https://youtu.be/ypb7kpQov30?t=336))
- Increase damage to advance Emperor. (Griffy 2026-04-23, [kD7KZ5zX6Ss 00:56:07](https://youtu.be/kD7KZ5zX6Ss?t=3367))
- More damage can help with Emperor kills. (Griffy 2026-01-29, [Rr5KiEflTWE 00:20:25](https://youtu.be/Rr5KiEflTWE?t=1225))
### 2025
- Kill Emperor after reaching the samurai map in world 6; he now drops a jewel instead of the old drops that unlocks world 7 (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Emperor became incredibly easy to fight (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Emperor HP scales slower; narrator beat difficult emperor day one so reap your emperor (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
- Emperor set needs seven equipment including Bramble emperor pendant unlocked in tasks (Will309 2025-11-10, [IGFyBgmhos8 0:0](https://youtu.be/IGFyBgmhos8?t=0))
### 2022
- Spend Emperor opals per day into the floor shop and party dungeons for a big boost starting World 5 (Griffy 2022-12-06, [OCFMMBCcHsw 00:08:44](https://youtu.be/OCFMMBCcHsw?t=524))
<!-- CLAIMS:END -->
