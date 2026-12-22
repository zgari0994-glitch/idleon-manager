"""New card page (queue 61, PLAN 5.8, A: Zack T103). Renders plans/brain.json (Layer 2 brain) as one card per
character in creation order, then the Global jobs, then the active plan (main-goal chain). Old cards.html untouched.
Each card = actions to take before parking, in brain order, plain English + short why, then AFK park + switch time.
Run: python3 model/cards_new.py  ->  plans/cards_new.html (published as idleon-brother.pages.dev/cards-new.html).
"""
import json, re, html
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# T229: Global sections by world. Worlds = Toolbox page paths (world-N/...); Fountain + Jar W5 per decisions T36/T37; Cogs = W3 construction.
WORLD_ORDER = ['W1', 'W2', 'W3', 'W4', 'W5', 'W6', 'W7', 'Account-wide']
GLOBAL_WORLD = {
    'Ore Munchers': 'W1',
    'Stamps': 'W1', 'Anvil': 'W1', 'Forge': 'W1', 'Bribes': 'W1', 'Post Office': 'W1', 'Statues': 'W1',
    'Islands': 'W2', 'Bubbles': 'W2', 'Vials': 'W2', 'Arcade': 'W2', 'Killroy': 'W2', 'Sigils': 'W2', 'Alchemy': 'W2', 'Dungeons': 'W2',
    'Refinery': 'W3', 'Equinox': 'W3', 'Atom Collider': 'W3', 'Cogs': 'W3', 'Death Note': 'W3', 'Armor Smithy': 'W3',
    'Salt Lick': 'W3', 'Printer': 'W3', 'Prayers': 'W3', 'Worship': 'W3', 'Traps': 'W3', 'Hat Rack': 'W3',
    'Cooking': 'W4', 'Rift': 'W4', 'Tome': 'W4', 'Breeding': 'W4', 'Lab': 'W4', 'Cape Vine': 'W4',
    'The Hole': 'W5', 'Gaming': 'W5', 'Fountain': 'W5', 'Jar': 'W5', 'Sailing': 'W5', 'Divinity': 'W5', 'Slab': 'W5',
    'Farming': 'W6', 'Beanstalk': 'W6', 'Emperor': 'W6', 'Sneaking': 'W6', 'Summoning': 'W6',
    'Clamworks': 'W7', 'Legend Talents': 'W7', 'Zenith Market': 'W7', 'Advice Fish': 'W7', 'Menagerie': 'W7', 'Coral Reef': 'W7',
    'Jelly': 'W7', 'Sushi': 'W7', 'The Button': 'W7', 'Gallery': 'W7', 'Glimbo': 'W7', 'Minehead': 'W7', 'Research': 'W7', 'Spelunking': 'W7',
    'Obols': 'Account-wide', 'Vault': 'Account-wide',
}
ORDER = ['Zemo', 'Cat', 'Ticles', 'Tastic', 'Bish', 'Tacular', 'Totle', 'Matic', 'Naut', 'Topher', 'Tachio']
E = lambda s: html.escape(str(s))
# game-style suffixes (K M B T Q QQ QQQ); past QQQ the e-number stays
SUF = [(1e21, 'QQQ'), (1e18, 'QQ'), (1e15, 'Q'), (1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')]


def plain(s):
    """Round e-notation numbers to game suffixes; drop code-ish bits (system prefix, '(#12)' ids)."""
    def rep(m):
        v = float(m.group(0))
        for t, sfx in SUF:
            if v >= t and v < t * 1000: return f"{v / t:.3g}{sfx}"
        return f"{v:.3g}".replace('e+', 'e')
    s = re.sub(r'\d+(?:\.\d+)?e[+-]?\d+', rep, str(s))
    s = re.sub(r'\s*\(#\d+\)', '', s)
    return s


def line(a):
    text = a['text']
    sysname = a.get('system') or ''
    if sysname and text.startswith(sysname + ':'): text = text[len(sysname) + 1:].strip()
    text = text[:1].upper() + text[1:]
    age = ''  # T131: old-save tag once per card header
    goal = '<span class="goal">your goal</span>' if a.get('tier') == 1 and a.get('goal') else ''
    goal += '<span class="rev">reviewed</span>' if a.get('reviewed') else ''   # T271
    sub = ''  # T200: list lines (Death Note 5 of N, salts, Tome, grouped Global systems) + a folded longer list
    if a.get('items'):
        sub = '<ul class="it">' + ''.join(f'<li{" class=in" if str(x).startswith("  ") else ""}>{E(plain(str(x).strip()))}</li>' for x in a['items']) + '</ul>'
    if a.get('more'):
        sub += f'<details><summary>{E(a.get("more_title") or "More")}</summary><ul class="it">' + ''.join(f'<li>{E(plain(x))}</li>' for x in a['more']) + '</ul></details>'
    return (f'<li><div class="t"><span class="sys">{E(sysname)}</span>{E(plain(text))}{goal}</div>'
            f'<div class="why">{E(plain(a.get("why") or ""))} {age}</div>{sub}</li>')


def oldtag(items):
    h = max((a.get('age_h') or 0 for a in items), default=0)
    f = sorted({(a.get('src') or '').removesuffix('.json') for a in items if a.get('failed_on')})
    t = f'<div class="age">{", ".join(f)} failed on this save: those lines are from an older save</div>' if f else ''  # T132 queue 63
    return t + (f'<div class="age">some lines are from a save up to {h:.0f}h older than this pull</div>' if h >= 1 else '')


def rev_tag(acts):
    """T271: a card says plainly when its lines are raw optimizer output Claude hasn't decided on yet."""
    n = sum(1 for a in acts if a.get('reviewed'))
    return '' if n and n == len(acts) else f'{n} of {len(acts)} reviewed' if n else 'not reviewed yet'


def card(nick, c, n):
    acts = c.get('actions') or []
    body = ''.join(line(a) for a in acts) or '<li class="none"><div class="t">Nothing to do before parking.</div></li>'
    p = c.get('park') or {}
    bc = c.get('before_claim') or []  # T131: ballot/shrine reminders on Global only, not every card
    before = ''.join(f'<li class="pre"><div class="t">Before claiming AFK</div><div class="why">{E(x)}</div></li>' for x in bc)
    park = ''
    if p:
        sw = f", {p['good_until']}" if p.get('good_until') else ''  # spec 50
        park = f'<div class="park"><b>{E(p["text"])}{E(sw)}</b> <span class="age">{"" if p.get("reviewed") else "not reviewed yet"}</span><div class="why">{E(plain(p.get("why") or ""))}</div></div>'
    else:
        park = '<div class="park none">No park pick in this save.</div>'
    return (f'<section class="card" id="{E(nick)}"><h2><span class="n">{n}</span>{E(nick)}'
            f'<span class="cnt">{len(acts)} to do{", " + rev_tag(acts) if rev_tag(acts) else ""}</span></h2>{oldtag(acts + ([p] if p else []))}<ol>{body}{before}</ol>{park}</section>')


def plan_block(b):
    """T141 queue 66 (A: Zack "Go"): computed only. Main goal + score + why from the scorer, the card lines on the
    main-goal system (with who), and creator-sourced chain lines with their source. No my-read text, no dev notes."""
    mg, ch = b.get('main_goal') or {}, b.get('chain') or {}
    out = ['<section class="card plan"><h2>Active plan</h2>']
    if not mg:
        return out[0] + '<p class="none">No main goal on this save.</p></section>'
    out.append(f'<p><b>Main goal: {E(mg.get("section"))}</b> {"(reviewed)" if mg.get("reviewed") else "(score " + E(mg.get("score", "?")) + ")"}. {E(mg.get("why", ""))}.</p>')
    lines = [(n, a) for n, c in (b.get('cards') or {}).items() for a in (c.get('actions') or []) if a.get('main')]
    if lines:
        out.append('<p class="sub">Lines on the cards for it</p><ol>')
        for n, a in lines:
            out.append(line(dict(a, text=f"{n}: " + a['text'].removeprefix((a.get('system') or '') + ':').strip())))
        out.append('</ol>')
    else:
        out.append('<p class="none">No card line on this system this pull.</p>')
    src = lambda x: x and 'my_read' not in str(x) and 'my read' not in str(x)
    hs = [h for h in ch.get('howto') or [] if src(h.get('source'))]
    st = [s for s in ch.get('steps') or [] if not s.get('my_read') and src(s.get('source'))]
    if hs or st:
        out.append('<p class="sub">Creator guidance</p><ul>')
        out += [f'<li>{E(h["how"])} <span class="src">{E(h["source"])}</span></li>' for h in hs]
        for s in st:
            at = f" at {s['at']}" if s.get('at') else ''
            out.append(f'<li>{E(s["from"].replace("_", " "))} {E(s["kind"])} {E(s["serves"].replace("_", " "))}{E(at)}: '
                       f'{E(s["what"])} <span class="src">{E(s["source"])}</span></li>')
        out.append('</ul>')
    out.append('</section>')
    return ''.join(out)

CSS = """
body{font:15px/1.4 -apple-system,system-ui,sans-serif;margin:0;background:#111;color:#eee}
header{padding:12px 14px;background:#1b1b1b;position:sticky;top:0;z-index:2;border-bottom:1px solid #333}
header .s{color:#aaa;font-size:13px}nav{display:flex;gap:6px;overflow-x:auto;padding-top:8px}
nav a{color:#9cf;text-decoration:none;font-size:13px;padding:3px 8px;border:1px solid #333;border-radius:12px;white-space:nowrap}
main{padding:10px;max-width:720px;margin:auto}
.card{background:#1c1c1c;border:1px solid #2e2e2e;border-radius:10px;padding:10px 12px;margin:0 0 14px}
h2{margin:0 0 8px;font-size:18px;display:flex;align-items:center;gap:8px}
h2 .n{background:#333;border-radius:50%;width:24px;height:24px;display:inline-flex;align-items:center;justify-content:center;font-size:13px}
h2 .cnt{margin-left:auto;font-size:12px;color:#aaa;font-weight:normal}
ol{margin:0;padding-left:20px}li{margin:0 0 8px}.t{font-weight:600}
.sys{display:inline-block;font-size:11px;font-weight:normal;color:#bbb;background:#2a2a2a;border-radius:4px;padding:0 5px;margin-right:6px}
.why{color:#aaa;font-size:13px}.age{color:#c96;font-size:12px}.goal{color:#6c6;font-size:12px;margin-left:6px}
.rev{color:#9cf;font-size:12px;margin-left:6px}.pre .t{color:#fc6}.park{margin-top:6px;padding:8px;background:#16263a;border-radius:8px}.none{color:#888}
.it{margin:4px 0;padding-left:18px;font-size:13px;color:#ccc}.it li{margin:0 0 3px}.it .in{margin-left:14px;color:#aaa}summary{color:#9cf;font-size:13px}.gw{margin:6px 0}.gw>summary{font-size:15px;color:#fff;padding:6px 0;cursor:pointer}
.plan p,.plan ul{margin:4px 0}.src{color:#777;font-size:12px}.sub{color:#aaa;font-size:13px}
"""


def global_card(b):
    """Global card after the T131 stamp merge. Shared by the page and chat (queue 92)."""
    g = (b.get('cards') or {}).get('Global')
    if g:  # T131: all stamp lines over the 0.1% bar as one line, cheapest first
        st = [a for a in g['actions'] if a.get('system') == 'Stamps' and not a.get('items')]   # grouped by spec 49 in the brain
        if len(st) > 1:
            def cst(a):
                m = re.search(r'costs ([\d.]+(?:e[+-]?\d+)?)\s*(QQQ|QQ|Q|T|B|M|K)?\b', a.get('why') or '')
                return float(m.group(1)) * {'K': 1e3, 'M': 1e6, 'B': 1e9, 'T': 1e12, 'Q': 1e15, 'QQ': 1e18, 'QQQ': 1e21}.get(m.group(2), 1) if m else 0
            st.sort(key=cst)
            one = dict(st[0], text='Level ' + ', '.join(re.sub(r'^Stamps: (L|l)evel ', '', a['text']) for a in st) + ' (cheapest first)',
                       why='; '.join(re.sub(r',? ?costs .*', '', a.get('why') or '') + ' (' + plain(re.search(r'costs ([^,;]+?)(?: coins)', a.get('why') or '').group(1) if re.search(r'costs ([^,;]+?)(?: coins)', a.get('why') or '') else '?') + ')' for a in st))
            i = g['actions'].index(min(st, key=lambda a: g['actions'].index(a)))
            g = dict(g, actions=[x for x in g['actions'] if x not in st]); g['actions'].insert(i, one)
    return g


def world_groups(g):
    """T229: Global split by world, in WORLD_ORDER. Returns [(world, actions)]."""
    groups = {}
    for a in g['actions']:
        groups.setdefault(GLOBAL_WORLD.get(a.get('system'), 'Other (no world set)'), []).append(a)
    return [(w, groups[w]) for w in WORLD_ORDER + ['Other (no world set)'] if w in groups]


def render(b):
    latest = b.get('latest_utc') or ''
    try:
        age_h = (datetime.now(timezone.utc) - datetime.fromisoformat(latest)).total_seconds() / 3600
        age = f"{age_h:.0f}h old" if age_h >= 1 else 'under 1h old'
    except Exception:
        age = 'age unknown'
    cards = b.get('cards') or {}
    nav = ''.join(f'<a href="#{n}">{n}</a>' for n in ORDER + ['Global', 'Plan'] if n in cards or n == 'Plan')
    parts = [card(n, cards[n], i + 1) for i, n in enumerate(ORDER) if n in cards]
    g = global_card(b)
    if g:
        # T229: Global split by world, each section collapsible and closed (A: Zack "split by world")
        secs = ''.join(f'<details class="gw"><summary>{E(w)} ({len(xs)} to do)</summary><ol>{"".join(line(a) for a in xs)}</ol></details>'
                       for w, xs in world_groups(g))
        pre = ''.join(f'<li class="pre"><div class="t">Before claiming AFK (all)</div><div class="why">{E(x)}</div></li>' for x in g.get('before_claim') or [])
        parts.append(f'<section class="card" id="Global"><h2>Global<span class="cnt">{len(g["actions"])} to do, any character</span></h2>'
                     f'{oldtag(g["actions"])}' + (f'<ol>{pre}</ol>' if pre else '') + secs + '</section>')
    parts.append(f'<div id="Plan">{plan_block(b)}</div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>IdleOn cards</title><link rel="manifest" href="/manifest-new.webmanifest"><link rel="apple-touch-icon" href="/icon-180.png"><style>{CSS}</style></head><body><header><b>IdleOn cards</b> '
            f'<span class="s">save {E(b.get("snapshot"))}, {age} at build. Main goal: {E((b.get("main_goal") or {}).get("section", "none"))}</span>'
            f'<nav><a href="/zack.html" style="color:#fc6;border-color:#664">Pull</a>{nav}</nav></header>'
            + (f'<div class="card age"><b>Optimizers failed on save {E(b["failed"]["save"])}:</b> {E(", ".join(b["failed"]["systems"]))}. '
               f'Their lines show older results.</div>' if b.get('failed') else '')
               + (f'<div class="card age"><b>Not on the cards (read error):</b> {E("; ".join(b["adapter_errors"]))}. '
                  f'Those lines are missing this pull, not done.</div>' if b.get('adapter_errors') else '')  # T154 queue 67
            + (f'<div class="card"><b>Reviewed by Claude: {E(", ".join(b["review"]["systems"]) or "nothing yet")}.</b> '
               f'<span class="why">' + ('Main goal and parks are reviewed too. ' if b['review'].get('main_goal') and b['review'].get('parks') else 'The main goal and parks are raw optimizer picks. ') + 'Everything else is not reviewed yet.'
               + (E(' Finished: ' + '; '.join(b['review_ended']) + '.') if b.get('review_ended') else '') + '</span></div>' if b.get('review') else '')   # T271
            + rank_block(b) + f'<main>{"".join(parts)}</main></body></html>')


def rank_block(b):
    """T273: biggest gaps to creator targets, recalculated every pull by model/account_rank.py."""
    v = b.get('review') or {}; r = [x for x in v.get('ranking') or [] if x['score'] > 0][:8]
    if not r: return ''
    new = v.get('new_advice') or {}
    li = ''.join(f'<li><div class="t">{E(x["system"])}{"" if x["system"] in v["systems"] else " <span class=age>not reviewed yet</span>"}</div>'
                 f'<div class="why">{E("; ".join(p["label"] + " " + format(p["now"], ",") + " of " + format(p["target"], ",") for p in x["parts"]))}. {E(x["why"])}</div></li>' for x in r)
    return (f'<section class="card" id="Gaps"><h2>Biggest gaps vs creators<span class="cnt">this save</span></h2><ol>{li}</ol>'
            + (f'<div class="age">New videos not read into these calls yet: {E(", ".join(new))}</div>' if new else '')
            + (f'<div class="age">Could not read: {E("; ".join(v["rank_missing"]))}</div>' if v.get('rank_missing') else '') + '</section>')


# ---- queue 92 (A: Zack T229): chat reads the same cards as the page, same text and order ----
def line_text(a, n):
    text = a['text']; sysname = a.get('system') or ''
    if sysname and text.startswith(sysname + ':'): text = text[len(sysname) + 1:].strip()
    text = text[:1].upper() + text[1:]
    goal = ' [your goal]' if a.get('tier') == 1 and a.get('goal') else ''
    goal += ' [reviewed]' if a.get('reviewed') else ''
    why = plain(a.get('why') or '').strip()
    out = [f"{n}. [{sysname}] {plain(text)}{goal}" + (f"\n   why: {why}" if why else '')]
    out += [f"   {'  ' if str(x).startswith('  ') else ''}- {plain(str(x).strip())}" for x in a.get('items') or []]
    if a.get('more'):
        out.append(f"   {a.get('more_title') or 'More'}:"); out += [f"     - {plain(x)}" for x in a['more']]
    return '\n'.join(out)


def card_text(b, nick):
    c = (b.get('cards') or {}).get(nick)
    if c is None: return f'no card for {nick} on this save'
    acts = c.get('actions') or []
    L = [f"## {ORDER.index(nick) + 1}. {nick} ({len(acts)} to do{', ' + rev_tag(acts) if rev_tag(acts) else ''})"]
    L += [line_text(a, i) for i, a in enumerate(acts, 1)] or ['Nothing to do before parking.']
    L += [f"Before claiming AFK: {x}" for x in c.get('before_claim') or []]
    p = c.get('park') or {}
    L.append((p["text"] if p["text"].lower().startswith("park") else f"Park: {p['text']}") + (f", {p['good_until']}" if p.get('good_until') else '') + (f" ({plain(p.get('why'))})" if p.get('why') else '') if p else 'No park pick in this save.')
    return '\n'.join(L)


def global_text(b, short=False):
    g = global_card(b)
    if not g: return '## Global: none on this save'
    L = [f"## Global ({len(g['actions'])} to do, any character)"]
    L += [f"Before claiming AFK (all): {x}" for x in g.get('before_claim') or []]
    for w, xs in world_groups(g):
        if short:
            L.append(f"- **{w}** ({len(xs)}): " + ' | '.join(plain(re.sub(r'\s+', ' ', a['text']))[:60] for a in xs))
        else:
            L.append(f"### {w} ({len(xs)} to do)"); L += [line_text(a, i) for i, a in enumerate(xs, 1)]
    return '\n'.join(L)


def brief_patch(b):
    """plans/brief.md keeps its header (goal, timers) from model/scope.py; Global + Characters come from brain.json."""
    f = ROOT / 'plans' / 'brief.md'
    head = f.read_text().split('\n## Global')[0].rstrip() if f.exists() else f"# Brief, save {b.get('snapshot')}"
    mg = b.get('main_goal') or {}
    if mg.get('reviewed'): head = re.sub(r'(?m)^Main goal:.*$', lambda m: f"Main goal: {mg['section']} (reviewed). {mg['why']}", head, count=1)
    L = [head, '', global_text(b, short=True), '', '## Characters (full card: python3 tools/card.py <nick>)']
    for n in ORDER:
        c = (b.get('cards') or {}).get(n) or {}; acts = c.get('actions') or []; p = c.get('park') or {}
        L.append(f"- {n} ({len(acts)} to do): " + ' | '.join(plain(a['text'])[:55] for a in acts[:3])
                 + (f" || {p['text']}" if p.get('text') else ''))
    f.write_text('\n'.join(L) + '\n')


if __name__ == '__main__':
    b = json.load(open(ROOT / 'plans' / 'brain.json'))
    (ROOT / 'plans' / 'cards_new.html').write_text(render(b))
    brief_patch(b)  # queue 92
    print(f"cards_new: {sum(len(c.get('actions') or []) for c in b['cards'].values())} lines, save {b.get('snapshot')}")
