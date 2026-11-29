"""Checklist cards (step B, Zack 2026-11-29): one full daily pass per character, in-game order, every line read live.
Replaces cards2/cards3 as the card output (wired into the Action in step C). Inputs, all live each pull:
  plans/cards.json (plan.py steps), syscheck.lines, goals.card_lines, brain/cant_miss.yaml, goals.anvil_line,
  goldfood.line, afk.pick. Filters: brain/ignore.yaml, status / nothing-needed lines, dated or hand-written status.
Every line = {id (Cat.07), sec, text, why, subs, src}. Active play is never on a card ("I have an hour" -> score.py --top).
Output: plans/checklist.json + plans/checklist_<save>.md. `python3 model/checklist.py Cat` = that card only (sample).
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'model'))
SAVE = (ROOT / 'snapshots' / 'LATEST').read_text().strip()
import ignore as IG
import score as S

NICK = S.NICK
C = json.load(open(ROOT / 'plans' / 'cards.json'))

# ---- what never reaches a card ----
STATUS = re.compile(r"nothing needed|nothing to buy|nothing open|: worship level \d+, charge full|printing: .*samples held|lab is fine|"
                    r"no samples and no prints|tome is at|charges much faster|If he ever becomes|: daily check$|^Killroy: \d+ skulls|^Triggers: 0 fired", re.I)
DATED = re.compile(r'\bsave 20\d\d-\d\d-\d\d|\(approved \d+/\d+\)')                     # hand-written status with a frozen date
DROP = re.compile(r"leave Royal Sampler on|Lab jewels: missing ones unlock from Royal Armory|Confirm current W7 map in game|"
                  r"Gem Shop.*paid only|^Not due today", re.I)                            # audit 2026-11-29 section 5: drop
NOT_LIVE = re.compile(r'now not in save(?: \(last written: [^)]*\))?')
ACTIVE = re.compile(r'\bactive[- ]first\b|\bactive overnight\b|\bactive session\b', re.I)
JARGON = [(re.compile(r'\s*\((?:[^()]*\b(?:Toolbox|AutoReview|parser|ledger)\b[^()]*)\)'), ''),
          (re.compile(r'\s*\[(?:[^\]]*\b(?:Toolbox|AutoReview|parser costs|model/)[^\]]*)\]'), ''),
          (re.compile(r'\s{2,}'), ' ')]

# ---- in-game order: (rank, section label, regex on system key + text) ----
ORDER = [
    (0, 'First', r"can't miss|unblocks other|baba yaga|weekly boss|boops"),
    (1, 'Claim ready stuff', r'toolbox_alerts|alerts'),
    (2, 'Gear + food', r'golden food|missing bag|inventory|equip'),
    (3, 'W1', r'anvil|stamp|statue|post office|owl'),
    (4, 'W2 Alchemy', r'alchemy|bubble|vial|liquid|cauldron|sigil|p2w|killroy|kilroy|arcade|materials'),
    (5, 'W3', r'worship|printer|print|refinery|salt|construction|cog|atom|prayer|trap|equinox'),
    (6, 'W4 Lab + Breeding + Cooking', r'\blab\b|lab_|breeding|pet|cooking|meal|rift'),
    (7, 'W5', r'divinity|coral|sailing|boat|captain|gaming|hole|islands|fractal'),
    (8, 'W6', r'summoning|familiar|farming|crop|sneaking|ninja|jade|beanstalk|emperor'),
    (9, 'W7', r'spelunk|minehead|glimbo|w7|meritocracy|rotation'),
    (10, 'Masterclass', r'tesseract|compass|grimoire|death note|arcanist|tempest|wraith'),
    (11, 'Points to spend', r'talent|library|checkout|super|points?\b|legend'),
]
WHY = {   # short default "why" per section when the planner gave none (plain English, not status)
    'First': 'time-limited or someone else is waiting on it', 'Claim ready stuff': 'ready now, sitting idle until claimed',
    'Gear + food': 'always-on bonuses', 'W1': 'daily W1 upkeep', 'W2 Alchemy': 'bubbles and vials are account-wide',
    'W3': 'keeps W3 production moving', 'W4 Lab + Breeding + Cooking': 'lab bonuses only count while connected',
    'W5': 'daily W5 upkeep', 'W6': 'daily W6 upkeep', 'W7': 'W7 progress', 'Masterclass': 'only this class can push it',
    'Points to spend': 'unspent points do nothing',
}


def section(key, text):
    for t in (str(key).lower(), str(text).lower()):   # the system key decides first, text only as fallback
        for rank, lbl, rx in ORDER:
            if re.search(rx, t): return rank, lbl
    return 12, 'Other checks'


def clean(s):
    s = str(s or '')
    for rx, rep in JARGON: s = rx.sub(rep, s)
    return s.strip().rstrip(':').strip()


def keep(text):
    return not (STATUS.search(text) or DATED.search(text) or DROP.search(text) or ACTIVE.search(text) or IG.hit(text))


def subs_ok(subs):
    return [clean(x) for x in subs or [] if keep(x) and not NOT_LIVE.search(x)]


def lines_for(name):
    L, have_sys = [], set()

    def add(key, text, why, subs, src, live=True):
        text = clean(text)
        if not text or not keep(text): return
        rank, lbl = section(key, text)
        L.append({'sec': lbl, 'rank': rank, 'text': text, 'why': clean(why) or WHY.get(lbl, ''), 'subs': subs_ok(subs), 'src': src, 'live': live})
        have_sys.add(lbl)

    # can't miss (cant_miss.yaml, counts read live; done-state not readable -> "check in game")
    import cantmiss as CM
    for t in CM.cant_miss(name):
        txt, _, why = t.partition('. Why: ')
        add("can't miss", txt, why, [], 'brain/cant_miss.yaml')
    ch = next(c for c in C['chars'] if c['name'] == name)
    # plan.py steps (live text from this save)
    for blk in ('daily', 'house'):
        for st in ch.get(blk) or []:
            do = st.get('do') or ''
            if re.match(r'Unlock: ', do): continue                                    # locked targets live in the GOAL lines
            m = re.match(r'Missing bag: (.+)', do)
            if m: do = f"Buy the missing bag {m.group(1)}"
            add(do.split(':')[0], do, st.get('why', ''), st.get('sub'), f'plan.py:{blk}')
    # syscheck (live numbers)
    import syscheck as SC
    for key, l, subs in SC.lines(name):
        if key == 'triggers': subs = [x for x in subs if 'DO NOW' in x]
        if key == 'lab_chars': subs = [x for x in subs if 'not in the lab' in x]
        if key == 'toolbox_alerts': l = re.sub(r'^Toolbox alerts', 'Ready to claim', l)
        add(key, l, '', subs, f'syscheck:{key}')
    # anvil setup (Zack 2026-11-28: show each character's anvil setup)
    import goals as GL
    try: add('anvil', GL.anvil_line(name), 'keep production and points moving', [], 'goals.anvil_line')
    except Exception as e: add('anvil', f'Anvil: check in game (read failed: {e})', '', [], 'goals.anvil_line', live=False)
    # GOAL blocks: live "now" kept; "not in save" -> one check-in-game line, only if that section has no live line
    for g in GL.card_lines(name):
        if g.startswith('Not due today'): continue
        sysname = g.split(' [')[0]
        rank, lbl = section(sysname, g)
        nxt = g.split('Next: ', 1)[1].split(' | ')[0] if 'Next: ' in g else ''
        srcs = re.findall(r'\[([^\]]+)\]', nxt)
        nxt = clean(re.sub(r'\s*\[[^\]]*\]|\s*\(\+\d+ more scored\)|\s*\((?:every character|own)[^)]*\)', '', nxt))
        if any(x['text'].lower().startswith(sysname.split()[0].lower()) for x in L): continue   # that system already has a live line
        if NOT_LIVE.search(g):
            if lbl in have_sys or not nxt: continue
            add(sysname, f"{sysname}: {nxt} (check in game: progress isn't in the save)", '', [], f'goals:{sysname}' + (f" ({'; '.join(srcs)})" if srcs else ''), live=False)
        else:
            now = re.search(r'now ([\d,.]+[KMBT]?) \(live\) -> ([^.|]{1,40}?)(?:\. |$)', g)
            add(sysname, f"{sysname}: {nxt}" + (f" (now {now.group(1)}, goal {now.group(2)})" if now else ''), '', [], f'goals:{sysname}' + (f" ({'; '.join(srcs)})" if srcs else ''))
    # golden food (new planner)
    import goldfood as GF
    gf = GF.line(name)
    if gf: add('golden food', gf['text'], gf['why'], gf['subs'], gf['src'])
    # dedupe identical text, sort by in-game order (stable inside a section)
    seen, out = set(), []
    for x in sorted(L, key=lambda x: x['rank']):
        k = x['text'].lower()[:80]
        if k in seen: continue
        seen.add(k); out.append(x)
    for i, x in enumerate(out, 1): x['id'] = f"{NICK[name]}.{i:02d}"
    return out


def park(name):
    """AFK park from afk.py candidates: first live, non-active row. Never a standing plan (plans.yaml retired 2026-11-29)."""
    import afk as A
    rows, _, _, _ = A.pick(name)
    rows = [r for r in rows if not ACTIVE.search(f"{r.get('where', '')} {r.get('why', '')}") and r.get('tier') != 'plan']
    if not rows: return {'text': 'Park: no live AFK pick (hole, flag it)', 'why': '', 'src': 'afk.py'}
    r = rows[0]
    loc = r.get('where') or ' / '.join(x for x in (r.get('world'), r.get('map'), r.get('mob')) if x)
    fin = r.get('fin', ('',))[0]
    why = re.sub(r'^Law 1 goal (\w+) \(.*?\)\)\. Unlocks: [^.]*\.?\s*', r'main goal is \1. ', clean(r.get('why', '')))
    why = re.sub(r'\d{1,3}(?:,\d{3}){3,}', lambda m: S_short(m.group(0)), why)[:220]
    return {'text': f"Park AFK: {clean(loc)}", 'why': why + (f". Until: {clean(fin)}" if fin and 'GAP' not in fin else ''),
            'src': f"afk.py:{r.get('tier')}"}


def S_short(n):
    n = float(str(n).replace(',', ''))
    for d, u in ((1e15, 'Q'), (1e12, 'T'), (1e9, 'B'), (1e6, 'M')):
        if n >= d: return f"{n / d:.3g}{u}"
    return f"{n:,.0f}"


def card(name):
    goal = [clean(p['do']) + (f" ({clean(p['why'])})" if p.get('why') else '') for p in next(c for c in C['chars'] if c['name'] == name).get('part') or []]
    return {'name': name, 'nick': NICK[name], 'goal': goal, 'lines': lines_for(name), 'park': park(name)}


def md(cd):
    out = [f"## {cd['nick']} ({cd['name']})"] + [f"Goal: {g}" for g in cd['goal']]
    sec = None
    for x in cd['lines']:
        if x['sec'] != sec: sec = x['sec']; out.append(f"\n**{sec}**")
        out.append(f"- [ ] {x['text']}" + (f" _(why: {x['why']})_" if x['why'] else '') + f"  `{x['id']}`")
        out += [f"    - {s}" for s in x['subs'][:10]]
    p = cd['park']; out += ['', f"**{p['text']}**" + (f" _(why: {p['why']})_" if p['why'] else '') + f"  `{cd['nick']}.park`"]
    return out


def save_age():
    import data as D
    return D.load().age_hours


if __name__ == '__main__':
    want = {v.lower(): k for k, v in NICK.items()}
    names = [want[a.lower()] for a in sys.argv[1:]] or list(NICK)
    cards = [card(n) for n in names]
    head = [f"# Checklist cards, save {SAVE} ({save_age():.1f} h old at build)", '']
    text = '\n'.join(head + sum((md(c) + [''] for c in cards), [])) + '\n'
    if sys.argv[1:]:
        (ROOT / 'plans' / f"checklist_sample_{'_'.join(sys.argv[1:])}.md").write_text(text); print(text)
    else:
        json.dump({'save': SAVE, 'cards': cards}, open(ROOT / 'plans' / 'checklist.json', 'w'), indent=1)
        (ROOT / 'plans' / f'checklist_{SAVE}.md').write_text(text); print('wrote', f'plans/checklist_{SAVE}.md')
