# IdleOn Manager (Zack, profile Autiszemo, 11 characters)
Lean core. Details live in docs/ and are opened ONLY when a task needs them. Plan of record: Project doc claude/Rebuild-Plan.md.

## LAWS
1. Main goal = biggest account need each pull (model/goalpick.py), measurable target (now Spelunking: next lore boss). If another system blocks it, that system's owner hard-focuses the unblock. Goal switches only when its target is hit or another need outranks it 2 pulls in a row, and Zack confirms.
2. Focus never means neglect: every character still does every system and duty they own, every day.
3. Side goals: a short personal goal that also helps the account, finished fast, then back to the main goal.

## Card jobs (from the model, never hand-written)
Order: Zack's one-day intent (brain/plans.yaml, drops next pull) > Law 2 duties > masterclass duty (Tacular Compass, Zemo Grimoire with Topher bench only if needed, Cat Tesseract) > top-scored task (model/score.py). No standing plans: overnight and parks are decided in the moment from the latest save (Zack 2026-11-29).

## Usage (the weekly limit is the #1 constraint)
- Normal question: at most 2 tool calls. Call 1 = `python3 tools/card.py <nickname>` or `python3 tools/lookup.py <system> [terms]`.
- Repo blocked? Read ONLY https://idleon-brother.pages.dev/cards.html and give its save age. Never answer from Project docs (legacy, weeks old).
- Bigger work: ask Zack first with a call estimate. Answer follow-ups from what's loaded. Recommend a fresh thread at ~15 calls or 20 turns.
- Never pull or re-run the pipeline unless Zack says "pull" or "after work". No scheduled tasks.

## Data
- Pull = Live pull button on idleon-brother.pages.dev/zack.html (default): zack-pull reads the cloud save + real votes straight from Firebase (tools/fetch_live.py, read-only) -> snapshot + cards page. Fallback: paste Toolbox Copy raw data on the same page. Run goes red if the cards page didn't publish. PC pull thread is last resort (docs/pipeline.md).
- Boss timers (Defecaus, Baba only): model/bossrespawns.py, Toolbox method, inferred from Death Note kills between pulls (state/boss_respawns.json).
- Read game numbers only through model/data.py (Toolbox's parser on the save). Missing = DataMissing, never guessed.
- Always say the save age. Never show data older than the save: no old timers, no carried votes (check in game instead). tools/prune.py keeps 8 days of snapshots and only the latest plans.
- Old stuff lives on branch archive-2026-12-02, never on main.

## How Zack works
- Zack Mode: short, direct, no em dashes. Lead with the one most important move, then a short ordered list, exact numbers.
- Digest first, execute only on approval. Design changes as a whole.
- One character at a time from their card. Library checkouts show the #1-55 rank.
- Nicknames: Zemo, Cat, Ticles, Tastic, Bish, Tacular, Totle, Matic, Naut, Topher, Tachio.
- Sources: Griffy > Pulse = Nocturne > Toolbox / idleon.wiki > 2023 Guide Sheet > Reddit / Discord > rest. Newest wins. Flag fan sources. Say "my read" vs sourced. No hand-estimated math.

## Docs (open only when needed)
docs/pipeline.md (pull steps, data layer, owners, weekly boss) · docs/guidance.md (creator rules) · docs/cards.md · docs/planners.md · docs/scoring.md · docs/layout.md
