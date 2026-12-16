# Locked spec text pulled word for word from thread handoffs (T200)

Whole handoff blocks, unedited, so nothing is paraphrased. Construction is in docs/decisions.md under T200.

## Dungeons / flurbos (T187), from commit ae17575

Thread 187, 2026-12-12. Latest save 20261211T2328 (live). No pull.
- Done: Dungeons / flurbos spec APPROVED (A: Zack "I like all of that"). Text: anyone/Global section, lines only when actionable: (1) Flurbo shop open rows in Griffy order Defence -> Class EXP -> Skilling EXP (level, next cost, flurbos owned); (2) Emperor's Opal (Black Opal, Griffy BiS 2025-10-31, 10,000 flurbos, Class Lv 150 to equip, rings bought in sequence) owned X of 11, next character = whoever is pushing; Defence row finished before Opals, Class/Skilling EXP after; (3) dice, keychains, pendants, star talent books = his call, no lines; (4) dungeon ballot week via existing ballot x Meritocracy check; no rank, credit or Block Chance lines.
- Facts: Defence 12/50: next 33, to max 6622; Class EXP 24/50: next 94, to max 5926; Skilling EXP 42/50: next 290, to max 2852 (Toolbox Upgrades.js calcUpgradeCost, isFlurbo). Save: 2,034 flurbos, 0 Opals, rings 0-3 owned. Flurbo income is run-driven, not passive: 1,639 (12-04) -> 2,034 (12-07), flat since; so no "est. days" line, show flurbos needed instead. Opal repeat-buy price unconfirmed (wiki silent).
- Half done: Islands trash spend (waits on Zack's in-game numbers, asked T177). Arcade, Killroy (+ spend), Weekly Boss, Ballot, Star Signs, Obols, Dungeons locked, not merged into Spec.md (Dungeons text lives only here + decisions.md until merged).
- Next: T188: next unspecced system on the Spec-W2-wip W2 pick list (spec pass: pull save + Toolbox data, sources Griffy first, draft, discuss, approval last).

## 3D Printer (T189), from commit 4ac8c7e

Thread 189, 2026-12-12. Latest save 20261211T2328 (live). No pull.
- Done: W3 3D Printer LOCKED (T189, Zack "Approve"). Locked text (exact): "Printer: each slot prints that character's fastest sample (most particles, Toolbox: 1 per 10M past the cap). Exceptions: slots printing a refinery fuel or feeding a locked plan (T150 Dreadlo) never swap (Zack T190: refinery fuels are a permanent need). A need, or a refinery fuel below the cap that someone samples, swaps a slot temporarily: hours = shortfall / print rate, the line shows particles lost, then swap back. Lines go on the character's own card only when there's an action. Tachio: no prints until the new meta, no line." Facts: overflow past 1.05B = particles (Zack); Toolbox parsers/world-3/printer.ts calcAtoms: (print over threshold)/1e7, live 73.8M/hr; 10/11 at 90% sample cap; Zack: refinery speed talents on two characters raise burn. Build checks: Fish8 vs Toolbox refinery fuel list (Zemo keeps it if fuel); first swaps from the data: Matic Copper -> Void ~1h (SEVERAPURPLE 760M/level, own 887M), Cat one Oak -> Tree7 ~4h (Refinery5 fuel, 74M stock).
- Half done: Islands trash spend waits on Zack (T177/T188). Locked, not merged into Spec.md: Arcade, Killroy, Weekly Boss, Ballot, Star Signs, Obols, Dungeons, Printer (T189).
- Next: T190: W3 spec pass continues with Refinery, then guide L92-L104 order (atom collider, equinox, buildings/construction, death note, L98 = check guide, prayers, traps, salt lick, armor smithy, hat rack) plus Bubba, Worship TD, Dilapidated Slush. Same process: pull save + Toolbox data, sources Griffy first, draft, discuss, approval last.

## Refinery line 5 + Atoms (T192), from commit 2a8cda0

Thread 192, 2026-12-12. Latest save 20261211T2328 (live). No pull.
- Done: W3 Refinery line 5 and W3 Atom Collider LOCKED (Zack "Approve"). Exact texts:
  - Refinery line 5: "Rank Crosslink up every time its power fills (biggest free lever: about 515 days to 100K vs about 1,100 never ranking). Materials Science points vs research EXP nodes is your call: with 1 to 4 levels, 400 / 327 / 276 / 239 days."
  - Atoms: "Use all your daily Boron uses, buy a Boron level, use the refill, and repeat. Order: Helium 9, Lithium 64, Aluminium 18, Boron 46-50 (use the refill after each), Helium 10, Fluoride/Nitrogen/Carbon/Oxygen 50, Neon 50, Aluminium 22, Silicon 20, Phosphorus 15, Helium 11. Hold Hydrogen, Sodium, Magnesium, Beryllium and Helium 12+."
  - Facts behind it (decisions.md T192): 200 Boron uses/day, unspent ones lost at reset (Zack); particle cost per use = floor(cost/1e9 x (index+1) x 1.04^index x 100) (Toolbox parsers/world-2/alchemy.ts getBubbleAtomCost), 35 to ~10K per use on his 51 eligible bubbles, negligible; income 5.46B/day real (Oak stock flat at 1.05B both saves while Oak prints ~1.2T, collider eats overflow; Toolbox 1.77B/day leaves that out, my read).
- Open: none on atoms. Not merged into Spec.md (no W3 section yet).
- Next: W3 order continues: Equinox (read Spec.md whole first).
- Still waiting: Islands trash spend (T177/T188). Locked, not merged into Spec.md: Arcade, Killroy, Weekly Boss, Ballot, Star Signs, Obols, Dungeons, Printer, Refinery line 5, Atoms.

## Equinox (T193), from commit c959211

Thread 193, 2026-12-12. Latest save 20261211T2328 (live). No pull.
- Done: W3 Equinox LOCKED (Zack "Approve"). Exact text:
  - "Equinox: one line on the Global card every pull: 'Equinox: spend levels in this order: [upgrades]'. The order comes from the upgrade engine's account-wide gain, with adapters at build time for Voter Rights (Ballot multiplier, tied to the Ballot lock), Food Lust, Lab Fuse, Metal Detector and Slow Roast. Until an adapter exists, an upgrade shows as 'not scored' and gets no levels. Open clouds are shown with progress, and each one's line goes in the review it belongs to (Pickle vial: Vials item 1; Killroy 2,000 run and Prime: Killroy lock; Glaciaxus: Dungeons lock; hats: Sneaking review). Locked upgrades are shown as targets once their unlock is found in the data."
  - Facts (decisions.md T193): bar 22.1k at 8.2k/hr (~2.7h/level); full at every login (Zack). Equinox Symbols 0/24 unlocked, no points (Zack confirmed). Food Lust 0/29 unlocked (Zack confirmed).
- Open: none on Equinox. Not merged into Spec.md (no W3 section yet).
- Next: W3 order continues: Construction (cog board, Salt Lick, Library; my read on order, no W3 list on file) (read Spec.md whole first).
- Still waiting: Islands trash spend (T177/T188). Locked, not merged into Spec.md: Arcade, Killroy, Weekly Boss, Ballot, Star Signs, Obols, Dungeons, Printer, Refinery line 5, Atoms, Equinox.
