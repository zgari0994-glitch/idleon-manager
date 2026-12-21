"""Phase 3 card split (Zack 2026-12-02): GLOBAL jobs vs CHARACTER chores, plus the Q&A brief.
GLOBAL = a job truly anyone can do from any character (account UI: upgrade, claim, spend, assign), so it gets done on
whoever Zack is on and nothing stalls on characters he plays less. Everything else stays on its character's card.
The table is keyed by the card line's label (text before the first ':' or '('). Unknown label = CHARACTER (safe default).
Table = my read of the game, Zack-reviewed 2026-12-03.
Writes plans/brief.md each pull: the one small file Q&A threads read first.
"""
import datetime as _dt
from zoneinfo import ZoneInfo as _ZI
def _et(ts):   # Thread 17: epoch -> ET clock time (was printing the raw number)
    try: return _dt.datetime.fromtimestamp(float(ts), _ZI('America/New_York')).strftime('%a %-I:%M %p ET')
    except Exception: return '?'
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

GLOBAL = {
    # W1
    'Stamps', 'Stamps by group', 'Statues', 'Statue turn-ins', 'Cards',
    # W2
    'Alchemy', 'Bubbles', 'Vials to max', 'Materials to watch', 'Arcade',
    # W3
    'Bug prints', 'Cog board', 'Construction', 'Equinox', 'Salt Lick', 'Refinery', 'Atoms', 'Ballot', 'Worship totems',
    # W4
    'Breeding', 'Breedability', 'Cooking', 'Rift',
    # W5
    'Gaming', 'Islands', 'Fractal Island', 'Sailing', 'Artifacts', 'The Hole',
    # W6
    'Farming', 'Beanstalk', 'Sneaking', 'Ninja knowledge', 'World bosses', 'World bosses + minibosses',
    # W7
    'Minehead', 'Spelunking upgrades', 'Spelunking target', 'Event shop', "This week's rotation", 'Amber spend', 'Zenith Market',
    # account
    'Caverns', 'Bubba', 'Clam Work', 'Palette', 'Snail Mail', 'Vault', 'Upgrade Vault', 'Achievements', 'Gallery',
    'Gallery + capes', 'Cape Vine', 'Gem / Event shops + votes', 'Voting', 'Menagerie', 'Luminous Menagerie', 'Research',
    'Slab', 'Storage', 'Sushi', 'Minigames', 'Library', 'Merits', 'Tourney shop',
}
# Zack 2026-12-03: Merits = anyone. Prayers: leveling = anyone, selections = per character. Summoning, Worship, Emperor showdowns,
# Kilroy = character jobs, stay on their owner.
PRAYER_LEVEL = re.compile(r'\b(level|upgrade)', re.I)


def label(text):
    return re.split(r'[:(]', text, 1)[0].strip()


def is_global(text):
    lb = label(text)
    if lb == 'Prayers': return bool(PRAYER_LEVEL.search(text)) and not re.search(r'\b(equip|select)', text, re.I)
    return lb in GLOBAL


def split(cards):
    """Pull GLOBAL lines off every character card into one Global card (deduped). Returns (global_card, cards)."""
    G, seen = [], set()
    for cd in cards:
        keep = []
        for x in cd['lines']:
            if not is_global(x['text']): keep.append(x); continue
            k = x['text'].lower()[:80]
            if k in seen: continue
            seen.add(k); G.append({**x, 'from': cd['nick']})
        cd['lines'] = keep
        for i, x in enumerate(keep, 1): x['id'] = f"{cd['nick']}.{i:02d}"
    G.sort(key=lambda x: x['rank'])
    for i, x in enumerate(G, 1): x['id'] = f"G.{i:02d}"
    return {'name': 'Global', 'nick': 'Global', 'goal': ['Anyone can do these: do them on whichever character you are on'],
            'lines': G, 'park': {'text': '', 'why': '', 'src': ''}}, cards


def _short(s, n=110):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def brief(save, age_h, gcard, cards):
    """plans/brief.md: save age, main goal, timers, global list, one short block per character. Kept small on purpose."""
    L = [f"# Brief, save {save} ({age_h:.1f} h old at build)", '']
    try:
        import goalpick as GP
        s = GP.status()
        L += [f"Main goal: {s['goal']}: {_short(s['target'], 140)} ({s.get('basis', 'my read: scorer top need')})",
              f"Next: {'; '.join(_short(x, 90) for x in s['runners_up']) or 'none'}"]
        if s.get('todos'):   # T267c: quick buys are to-dos, never the main goal
            import mainpick as M
            L.append('To-dos (quick buys): ' + '; '.join(_short(M.text(m), 90) for m in s['todos'][:5]))
    except Exception as e:
        L.append(f"Main goal: read failed ({e})")
    try:
        t = json.loads((ROOT / 'plans' / 'boss_timers.json').read_text())
        L.append(f"Timers: Defecaus {t.get('defecaus', '?')}; Baba " + ('up' if t.get('baba_up') else f"back {_et(t.get('baba_back'))}"))
    except Exception:
        pass
    L += ['', f"## Global ({len(gcard['lines'])}): anyone, on whoever you're on, by world"]
    by = {}
    for x in gcard['lines']: by.setdefault(x['sec'], []).append(x)
    for sec, xs in by.items():
        L.append(f"- **{sec}** ({len(xs)}): " + ' | '.join(f"{x['id']} {_short(x['text'], 50)}" for x in xs))
    L += ['', '## Characters (full card: python3 tools/card.py <nick>)']
    for cd in cards:
        top = [x for x in cd['lines'] if x['sec'] in ('First', 'Masterclass')][:3] or cd['lines'][:2]
        L.append(f"- {cd['nick']} ({len(cd['lines'])} lines): " + ' | '.join(_short(x['text'], 55) for x in top)
                 + (f" || {cd['park']['text']}" if cd['park'].get('text') else ''))
    return '\n'.join(L) + '\n'
