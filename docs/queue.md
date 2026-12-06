# Build queue + Last handoff (moved from PLAN.md section 4, Thread 55, A: Zack "1+2")

Part of the plan of record: claude/PLAN.md (Project doc) holds the locked rules; this file holds the queue and the handoff so they can be patched in place. Full detail of every DONE item lives in docs/decisions.md (search the thread number).

## Last handoff
Thread 75, 2026-12-05. Runner head a4f056a, manager head = this commit, corgan head 17adcff. Latest save 20261205T1917 (live pull, Zack).
- Done: queue item 40 (Gaming, ~40s), in the pull. Engine ~8.7 min alone.
- Half done: none. Setup note: runner is private, clone it after add_repo (git clone --depth 1), not gh repo clone (GraphQL blocked). Snapshot path = snapshots/<contents of snapshots/LATEST>.
- Next: queue item 41 (goes straight into the pull).
- Open [?]: none. Tabled: brother Research guard.

## Rules  [LOCKED 2026-12-05, Zack, Thread 41: "Go", "I don't want to pick, I want this list to be done faster"]
One numbered list, each item DONE or TODO. Every thread takes the first TODO, works it to DONE, marks it DONE here (one line + commits; detail goes to decisions.md), and moves to the next TODO in the same thread while calls allow. Handoff never offers options, it only names the next TODO. New bugs get added as queue items (placed by what they block), never as "your call" notes. Queue items are pre-approved: no asking first (PLAN 2.10 exception). Still ask Zack only when an item needs a real design decision from him; then quote the exact text, and work the next TODO while waiting. Things only Zack can do in game are not queue items (Zack-only list below). Update this file with in-place edits, never a full rewrite.

## Queue
1. DONE (T42, runner fa7251f, manager 9a846e5): Zemo/Cat/Tacular sim = his Forms toggle on Auto; form classes also run Forms Off in Statues + 3 Clamworks sim buttons, both kept (A: Zack T42 "run both side by side").
2. DONE (T43, runner 9141d13 + a9a84ce, manager 6b6f107): Clamworks buttons on every character on first pull, then saved best only (state/clamworks-best.json; best = highest pearls/hr across both modes). Delete state file to redo.
3. DONE (T43, runner 1f7c312, manager 1bca1c5): Research free_points = points that can't raise EXP (his meaning); relabeled.
4. DONE (T44, runner b1c4f92, manager c69afb6): 0s push failures = invalid YAML; runner pre-commit hook (git config core.hooksPath .githooks).
5. DONE (T44, runner c4ba227, manager 284e040): Cglunko. Cove locked on all 11; Grow DR untested until it unlocks.
6. DONE (T45, runner 82f2ba4, manager 03929ca): Opal.
7. DONE (T45, runner be58250, manager cc2e599): Prisma, all 4 tabs, ~8 min, ~7 MB. Known his-code row error: Quicc "Cuz I Catch Em All".
8. DONE (T45, runner b7e18e5, manager eb9cb23): Monument.
9. DONE (T45, runner 5c0d40e, manager 609bc90): Glimbo (Run until affordable = first material only; all >8 min).
10. DONE (T46, runner 49213d0, manager 7a2eec0): Minehead.
11. DONE (T46, runner 8e5a0f0, manager 679fe19): Fishing.
12. DONE (T47, runner b5a326d, manager 1d30211): Coin multi.
13. DONE (T48, runner 8125d35, manager 5124266): Pickle (DPS stand-in = my read).
14. DONE (T48, manager 2f55e92): Batch pass on 20261205T1917, chain 31m22s, all clean.
15. DONE (T49-52, last runner 658041f, manager 9e77b7f): Stat engine (Idleoneer Stat Optimizer rebuild). ON DEMAND ONLY, never in the pull (A: Zack T49). Dispatch: gh api -X POST repos/zgari0994-glitch/idleon-runner/actions/workflows/statengine.yml/dispatches -f ref=main -f 'inputs[char]=Zemo' -f 'inputs[stat]=kills'. Talents respec shown only past 5% bar (SE_TALENT_BAR). Validation vs Idleoneer = Zack by hand.
16. DONE (T53, manager 9b2b1d6): Tier B expanded into 17-54; Toolbox parse layer already exists.
17. DONE (T54, runner 025d9b2, manager c4b75fb): Upgrade-order engine (run-upgrades.mjs, ADAPTERS list/get/set, group testing, +1 re-score per character per stat, ranked by gain per cost, no pick) + Stamps. In cogs.yml.
18. DONE (T55, runner a10c684, manager b8ae37e): Bubbles (his bubbleUpgradeCosts; cauldronInfoData[8] filled from Toolbox for his call only) + Vials (random roll, cost null). Ranked by raw gain, costs beside it. Engine total 189s, timeout 900.
19. DONE (T56, runner 609bde4): Post Office (per-character adapter support added; cost 1 box point, unspent points beside it). ~7s.
20. DONE (T57, runner 38d537c): Prayers (per character; all 19 maxed on his account, so 0 rows; equipped list per character; soul cost beside raw gain). +4s.
21. DONE (T58, runner 53124d1): Star Signs (swap adapter: slot x unlocked sign not already active, each tested alone; point cost beside it, budget not checked). His account: Infinite Star Signs 83 covers all 80 unlocked signs, so 0 swaps and every equipped slot flagged redundant; 1 locked (Glimmer of Beyond). +4s.
22. DONE (T59, runner ce93fd8): Arcade (+1 per shop row from his arcadeUpgData; 100/101 scored as gold/cosmic tier, 102 maxed; ball cost per level in neither source = null, raw gain ranked, ball counts beside it; in_rotation flag). His account: 78 rows, 2 maxed, 25 move a stat. ~32s alone on 2 cores.
23. DONE (T60, runner e07f172): Salt Lick (Toolbox rows; next cost = Toolbox page formula floor(baseCost x increment^level); different salt per row so cost null, raw gain ranked, next_cost/owned/affordable beside it). His account: 11 rows, 8 maxed, 3 open (Refinery speed 80/100, Damage 195/250, Cooking mastery 37/100), all affordable now. ~6s.
24. DONE (T61, runner 5b9db30): Sigils (+1 tier per sigil from cauldronP2WData[4]; cost = charge still needed, one currency, ranked by gain per charge; hours on one char at Toolbox sigil speed 641/hr beside it; Toolbox nextCost null = maxed_for_now). His save: 23 rows, Pea Pod jade (next tier not open), Pipe Gauge + Trove boosted, 20 at base unlocked tier, 0 ethereal/eclectic; only Trove has chars assigned (Cat, Ticles, Naut, Topher). ~32s.
25. DONE (T62, runner 2bcc40a): Atom Collider (atomsData; Toolbox next cost with divisor applied, one currency = particles, ranked by gain per particle, affordable flag; Neon cost cut = raw cost change only: -0.36% on every atom cost, ~9.5M particles off the next level of open rows). His save: 11 open, 3 maxed, 3 locked (#14-16), 320M particles; 3 rows move a stat (Helium + Neon damage, Aluminium skill eff), 8 no stat effect in his descriptors. ~9s.
26. DONE (T63, runner 81cba05): Anvil (per character; +1 EXP/Speed/Capacity point, cost 1 anvil point; points feed no stat descriptor, so scored as raw anvil change on his anvilProductionStats; next point coin/material price beside it). His save: EXP point ~+0.9-1.1% EXP multi vs Speed ~+0.06-0.08%, Capacity ~+0.2-0.3%; unspent points on 10 chars (Ticles 60, Tacular 56), Topher -426 flagged. ~5s.
27. DONE (T65, runner 25f2b84): Forge (account-wide; Toolbox forge.upgrades rows, level checked vs his ForgeLV, next coin cost; forge state beside it). His save: all 6 upgrades maxed (16 slots, 700% speed, 178M ore cap), 0 rows; 0 of 16 slots hold ore at save time. ~8s.
28. DONE (T65, runner 7c95090): Bribes (account-wide one-time buys; his bribeStatusData 0->1 re-scored through getBribeBonus; Toolbox name/effect/price/state beside it). His save: 40 of 41 bought; the 41st is the game's 'no more bribes' filler, flagged placeholder in locked. 0 rows. ~6s.
29. DONE (T66, runner c97262b): Hat Rack (account-wide swap adapter: each premium hat not on his rack, S.spelunkData[46], put on alone and re-scored; his premhat UQ + base stats x hatrack multi, +1% multi per hat; cost null, gem shop / event hats, raw gain ranked; in_storage flag = hat in a chest/inventory). His save: 42 of 93 racked (multi 1.52), 51 rows, 0 in storage, save matches Toolbox. Top: Time Traveler Top Hat (credited kills ~+45%), Warlock Hat (class EXP ~+18%, damage ~+19%), Festive Beast Mask (coins ~+23%), Fanned Blossomage (drop rate ~+2%). ~92s alone on 2 cores.
30. DONE (T67, no build): Obols BIS already covered by stat engine item 15 (T51, runner 1a7d74d): personal board swaps from shared obol inventory, on demand. Family board NOT swapped (shared by all 11, my read), flagged.
31. DONE (T67, runner 45eeb9c): Equinox (account-wide; his dreamData[i+2] from save/data.js, not saveData; Toolbox equinox rows with cloud-raised max; cost = 1 full bar per level, raw gain ranked; bar now/required/rate/hours to full + open clouds beside it). His save: 72 levels, 31 clouds, save matches Toolbox; 7 open, 5 maxed, 2 locked (Nonstop Studies, Hmm...); Equinox Symbols tops most stats (~+1% HP, ~+0.5% Catching eff), Faux Jewels drop rate ~+0.06%; 4 move no stat (Slow Roast Wiz, Lab Fuse, Metal Detector, Food Lust). ~12s on 2 cores.
32. DONE (T68, runner 9d0cab3): Cape Vine (account-wide swap adapter like hat rack: each eligible cape not on his vine, spelunkData[54], put on alone and re-scored; Toolbox capeVine rows; cost null, drops/crafts/events; in_storage flag; golden slot contents beside it, no reorder tested). His save: 15 of 23 on the vine (multi 1.15), 8 rows all unacquired, 0 in storage, save matches Toolbox; golden slot holds Radiant Amarok Backstabber (10% defence). ~14s. In the pull from runner 124a987 (Zack OK T69).
33. DONE (T69, runner 51d715a): Tome adapter, info only (tome_lines: qty, points/max, next 10% step qty via corgan's tomePCT on Toolbox x1-x3, next colour tier; 0 mismatches vs Toolbox; ~1s). In the pull from runner 124a987 (Zack OK T69).
34. DONE (T70, runner 6daeadf): Gallery (account-wide swap adapter: nametag +1 level from spelunkData[17], trophy not on a podium put alone on the first empty podium from spelunkData[16]; cost null, raw gain ranked; no podium reorder tested). His save: 48 rows (37 nametag, 11 trophy), 15 maxed, 0 mismatches; 15 podiums, 2 empty; Club Member + Original Gamer in gallery inventory. ~100s. In the pull.
35. DONE (T71, runner 679948d): Menagerie (account-wide; his menagerieData[3] boost +1, [2] unowned unlock 0->1; Toolbox Lumi cost, gain per Lumi; locked = rank / not visible). His save: rank 7, 11.2k Lumi, ~307/hr; 6 boost rows, all 7 visible unlocks owned, 37 locked, 0 mismatches; 0 rows move a stat (cost list). ~7s. In the pull.
36. DONE (T71, runner 55ab9f1): Zenith Market (account-wide; his spelunkData[45][i] +1, max = ZenithMarket[i][3]; Toolbox next cost in clusters, gain per cluster; no unlock gate in Toolbox rows, all listed = my read). His save: 11 clusters, 12 rows, 0 maxed, 0 mismatches; TRUE ZEN (coins ~+1%, class EXP ~+0.05%) and SUPER DUPERS (drop rate ~+0.01%) move stats, 8 no stat effect; TRUE ZEN (10) + LAMP BOOST (6) affordable. ~18s. In the pull.
37. DONE (T72, runner 021dd8c): Legend Talents (account-wide; his spelunkData[18][originalIndex] +1 (legendPTSbonus); Toolbox legendTalents rows, max with fever raises; cost 1 Legend Point per level (levels sum 80 = points spent), raw gain ranked; no unlock gate in Toolbox rows, all under max listed = my read). His save: 81 points, 80 spent, 1 left, 119 max spendable; 14 rows, 28 maxed, 0 mismatches; Midusian Appetite tops most stats (class EXP ~+4.5%, damage ~+10%, coins ~+5%), 11 rows no stat effect. ~18s. In the pull.
38. DONE (T73, runner 394ef48): Emperor (account-wide swap adapter; wins = his olaData[369], win r gives type EmperorBon[2][r % 48]; one row per bonus type = that type's next win alone (per-win value scaled (c+1)/c, so only that type rises; type never won = win count raised, flagged cumulative); win order fixed, so cost null, raw gain ranked; wins_away / at_win / attempts / next fights' boss HP beside it). His save: 86 wins, 5 attempts (11 max), 12 rows, per-type counts = Toolbox (0 mismatches); only Summoning Winner Bonuses (42 wins away; damage ~+0.4-0.8%, class EXP ~+0.2%) and Drop Rate (9 away; drop rate ~+0.13%) move stats, 10 no stat effect (stealth, bones, dust, farming cost, opals, equinox, tachyons, bits, 2x W7). Next win (87) = Gaming bits. ~22s. In the pull.
39. DONE (T74, runner 120364f): Beanstalk (account-wide; his ninjaData[104] per EMPORIUM_FOOD_SLOTS food, +1 tier re-scored (10k/100k/1M stack = his 1000 x 10^level); next stack beside it; different food per row, cost null, raw gain ranked; max 3 = my read). His save: both emporium unlocks owned, 17 foods, 10 maxed, 7 rows, 0 mismatches vs Toolbox. Top: Golden Peanut (Mining eff ~+42%), Golden Jam (max HP ~+35%), Golden Saltwater Taffy (Spelunking EXP ~+9%), Golden Kebabs (damage ~+7% on Zemo), Golden Bread (coins ~+5%), Golden Cake (drop rate ~+4%). Golden Sugar Cookie (also drop rate) moves nothing: his code counts only the first beanstalk food per effect. ~7s. In the pull.
40. DONE (T75, runner a4f056a): Gaming adapter (superbits from gamingData[12] letters N2L[originalIndex], cost bits, gain/cost ranked; palette colours = spelunkData[9] levels, cost null, level-up is a harvest chance). His save: 0 mismatches vs Toolbox, 50 rows (37 unbought superbits + found palette colours), 21 locked colours, 35 superbits owned; bits 1.0e63, cheapest unbought Peripheral Vision 6e63. Top stat movers: Timmy Talented (class EXP ~+0.5%), Prayers Begone (Tachio coins). ~40s. In the pull.
41. TODO: Summoning upgrades adapter.
42. TODO: Islands adapter.
43. TODO: Tesseract adapter.
44. TODO: Grimoire adapter.
45. TODO: Compass adapter.
46. TODO: 3D Printer best sample method (not upgrade order: rank sample options per character from the save; Toolbox printer logic cross-check).
47. TODO: Death Note (kills to next tier / eclipse per monster from the save, raw list, no pick).
48. TODO: Owl / Kangaroo / Bubba clickers (upgrade order through the engine where they move a descriptor, else cost list).
49. TODO: Tier C Breeding (shiny / breedability priority plan, Toolbox breeding + corgan breeding).
50. TODO: Tier C Refinery global flow (salts never fill or stall, Toolbox refinery).
51. TODO: Tier C Cards (best character + location per card, Toolbox cards/cardMath + corgan cards).
52. TODO: Tier C Summoning battle plan (Toolbox + corgan summoning).
53. TODO: Tier C Traps (best trap/critter loop, Toolbox + corgan trapping).
54. TODO: Tier C Lab (tracked only, Zack: no help needed) + batch pass on one pull for everything built since item 14.

## How to build
- Lean startup (usage, A: Zack T56): read PLAN.md + this file only. No memory reads, no project_search. Clone only the repos the item needs (adapters: manager + runner + corgan at state/last-good.txt).
- Batch adapters: 2-3 per thread so startup cost is shared; hand off at ~15 calls.
- Adapter recipe (don't read run-upgrades.mjs whole): `grep -n "^  [a-z_]*: {\|^const WANT_SYS" run-upgrades.mjs` then read only the closest existing adapter as a model (global: stamps/bubbles/vials; per character: post_office). Shape: `name: { currency, perChar?: true, list(ci?) -> { rows, locked, maxed?, name_mismatch?, ...extras }, get(r), set(r, lv) }`. Row = { key (unique, per-char keys include ci), name, category, effect, level, max_level, cost (number = gain/cost ranking, else null + cost_currency), ...ids for get/set }. Check Toolbox order against his data by name (mismatch list). Imports at top: add his data/customlists names to the existing import lines. Quick test: `UP_SYSTEMS=<name> node run-upgrades.mjs /tmp/corgan $S/raw.json.gz $S/tb_parsed.json.gz /tmp/x.json`. Engine already runs every adapter in the pull: no cogs.yml change.
- System item: runner hook on (git config core.hooksPath .githooks), scout his calc page + workers, on-load defaults, every tab, buttons at defaults, no pick, local run on latest save, cogs.yml step with YAML validated, decisions.md line, queue mark.
- Engine adapter (19-48): read the system from tb_parsed (levels, max, next cost, currency); prefer his own cost code if it exists (bubbles: bubbleUpgradeCosts); find where corgan's descriptors read it (js/save/data.js export or saveData key); add to ADAPTERS in run-upgrades.mjs (list / get / set); local run (UP_SYSTEMS=<name>, UP_CHARS=0 for a quick check); new adapters go straight into the pull (Zack OK past the 5 min engine bar, Thread 69); engine ~5.2 min, still tell Zack before anything that adds >5 min to the whole pull; decisions.md line; queue mark.

## Zack-only (in game, not queue)
- Sneak gear swap check (twin 6 Lotus Flower 326 -> Black Belt 85, proven=false).
- Killroy sim vs KRbest waits for a week with an eligible unused encounter.

## Open items (not queue work)
- Brother cog plan crashes inside corgan's code (workaround only).
- Research runtime with unspent grid points unknown.
- Brother Research guard: TABLED, decide when we reach brother's Research.
- Pull chain ~24 min + engine ~3 min on later pulls (60 min job limit). Don't add >5 min without telling Zack.
- results size: prisma ~7 MB, afk 1.5 MB, upgrades ~1.3 MB, dropdmg 1.2 MB, fishing 1.1 MB per pull. Check repo growth at the batch pass.
