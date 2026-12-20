# Queue 96 step 1: card/site reset design spec (T236, save 20261220T1548). APPROVED (A: Zack T236 12-20 "I approve everything").

## Template: one code path for every system (model/layers.py)
Each of the 105 systems in model/system_index.yaml returns the same 5 blocks. No hand-written per-system card text.
1. Behind: the system's stage (AutoReview tier inside its stage group) vs the account stage. Score = stage gap x tier gap, weighted by how long the next tier takes (Zack 12-10: hard + slow goals score lower per day). Most-behind first.
2. Creators: per stage, what drives the system and any efficiency tech. Rows live in a new `stages:` block in brain/systems/<sys>.md, each with source + video + timestamp. Source order = PLAN 2.15. Nothing found = row labeled "my read" and the system goes on the creator gap list (Zack 12-16).
3. Your data vs that: every driver in block 2 gets a live read via model/data.py (now vs target). Missing field = DataMissing, never guessed.
4. Steps: exact moves to the next tier, from that system's optimizer or planner (runner results/ or model/*.py). A validator drops any line that is not a move with a named target and a number (kills "spend land rank points", "4 of 11 fights banked").
5. Consider: shared resources other systems also want (one combined call, Zack 12-16), rare windows (ballot x Meritocracy, avalanches), cost of his active goals vs the optimizer path (PLAN 7.4).

## Stage scale
Backbone = Toolbox AutoReview stage groups (Early W6, Mid W6, Late W6, Early W7, Mid W7, Late W7, Practical Max, True Max). Every system in system_index.yaml already maps to an AutoReview section. Idea from sharkebu/idleon-advisor (GPL): per-system stage vs account stage; ideas only, own code.
Account stage = the stage group where most systems sit (my read; open question 1).
Systems where AutoReview tiers miss what matters (e.g. sailing boats to 400) get an extra ladder from creators in the stages block, else labeled my read.

## Daily cards (moves only)
Per character, in creation order: block 4 lines from the systems that character owns (PLAN 7.6), ordered most-behind system first, then by gain within a system. Each line = the move + a few words why ("Sailing, 1 stage behind"). Ends with park spot + switch time. Global card = same rule for jobs anyone can do. Nothing from blocks 1-3 or 5 on a card except that short why; each line links to its system page.

## Site
One generated page per system (all 105): behind gauge, then the 5 blocks in order. Index page sorted most-behind first. cards.html stays until the new cards are reviewed on one pull (PLAN 5.4).

## Optimizer -> block 4 feed (blocks 1-3 come from AutoReview, stages block, data.py for every system)
Sailing <- runner sailing.json + model/sailing.py: captain shop buys (name who to fire), fleet moves as captain letter -> boat number, boat by boat as each docks (my read order), boats-to-400 progress + any equally fast route with better odds.
Trapping <- traps.json: who, critter, trap type, all 11.
Cogs <- cogs.json: crafts per day (cap from source, Zack thinks 6), which cogs to delete, board vs current best, plus a visual board he can run.
Emperor <- model/emperor.py: keep buffs vs reset once fights stop winning, sourced answer or flagged as a creator gap.
Farming land rank <- farming.json: exact point buys, not "spend points".
Jelly, research, coral kid, sneak, afk, killroy, cooking, vman, spelunk, royal, statues, clamworks, cglunko, opal, prisma, monument, glimbo, minehead, fishing, coin multi, pickle, fountain, jar, worship, refinery, printer, deathnote, books, cards, upgrades (stamps, bubbles, vials, post office, star signs, arcade, salt lick, sigils, atoms, anvil, forge, hat rack, obols) <- their results file, unchanged.
Systems with no optimizer <- creator rows in the stages block turned into steps.

## Build (step 2+)
Shared engine first (layers.py, validator, page template, card writer), then systems in live most-behind order, a batch per thread. Then one pull, review all 11 cards with Zack.

## Zack's answers (T236)
1. Account stage = stage group where most systems sit: yes.
2. Sailing fleet moves boat by boat as each docks, captain letter -> boat number: yes (now his call, not my read).
3. Systems not behind: anything that progresses the account goes on cards (sorted below most-behind): yes.
4. One generated page for all 105 systems: yes.
