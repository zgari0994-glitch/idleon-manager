"""New card page (queue 61, PLAN 5.8, A: Zack T103). Renders plans/brain.json (Layer 2 brain) as one card per
character in creation order, then the Global jobs, then the active plan (main-goal chain). Old cards.html untouched.
Each card = actions to take before parking, in brain order, plain English + short why, then AFK park + switch time.
Run: python3 model/cards_new.py  ->  plans/cards_new.html (published as idleon-brother.pages.dev/cards-new.html).
"""
import json, re, html
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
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
    age = f'<span class="age">from a save {a["age_h"]:.0f}h older</span>' if a.get('age_h') else ''
    goal = '<span class="goal">your goal</span>' if a.get('tier') == 1 and a.get('goal') else ''
    return (f'<li><div class="t"><span class="sys">{E(sysname)}</span>{E(plain(text))}{goal}</div>'
            f'<div class="why">{E(plain(a.get("why") or ""))} {age}</div></li>')


def card(nick, c, n):
    acts = c.get('actions') or []
    body = ''.join(line(a) for a in acts) or '<li class="none"><div class="t">Nothing to do before parking.</div></li>'
    p = c.get('park') or {}
    bc = c.get('before_claim') or p.get('before_claim') or []
    before = ''.join(f'<li class="pre"><div class="t">Before claiming AFK</div><div class="why">{E(x)}</div></li>' for x in bc)
    park = ''
    if p:
        sw = f", switch in ~{p['switch_hours']}h" if p.get('switch_hours') else ''
        park = f'<div class="park"><b>{E(p["text"])}{E(sw)}</b><div class="why">{E(plain(p.get("why") or ""))}</div></div>'
    else:
        park = '<div class="park none">No park pick in this save.</div>'
    return (f'<section class="card" id="{E(nick)}"><h2><span class="n">{n}</span>{E(nick)}'
            f'<span class="cnt">{len(acts)} to do</span></h2><ol>{body}{before}</ol>{park}</section>')


def plan_block(b):
    mg, ch = b.get('main_goal') or {}, b.get('chain') or {}
    out = [f'<section class="card plan"><h2>Active plan</h2>']
    if mg: out.append(f'<p><b>Main goal: {E(mg.get("section"))}</b>. {E(mg.get("why", ""))}.</p>')
    hs = ch.get('howto') or []
    if hs: out.append('<ul>' + ''.join(f'<li>{E(h["how"])} <span class="src">{E("my read" if h["source"] == "my_read" else h["source"])}</span></li>' for h in hs) + '</ul>')
    st = ch.get('steps') or []
    if st:
        out.append('<p class="sub">What feeds it</p><ul>')
        for s in st:
            at = f" at {s['at']}" if s.get('at') else ''
            out.append(f'<li style="margin-left:{(s["depth"] - 1) * 14}px">{E(s["from"].replace("_", " "))} {E(s["kind"])} '
                       f'{E(s["serves"].replace("_", " "))}{E(at)}: {E(s["what"])} '
                       f'<span class="src">{E("my read" if s.get("my_read") else s.get("source", ""))}</span></li>')
        out.append('</ul>')
    gg = b.get('goal_gaps') or []
    for g in gg:
        out.append(f'<p>Goal {E(g["id"])}: ' + (E(g['note']) if g.get('note') else
                   f'{g["lines"]} lines moved first, {g["jumped"]} higher-ranked lines pushed back') + '</p>')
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
.pre .t{color:#fc6}.park{margin-top:6px;padding:8px;background:#16263a;border-radius:8px}.none{color:#888}
.plan p,.plan ul{margin:4px 0}.src{color:#777;font-size:12px}.sub{color:#aaa;font-size:13px}
"""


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
    g = cards.get('Global')
    if g:
        parts.append(f'<section class="card" id="Global"><h2>Global<span class="cnt">{len(g["actions"])} to do, any character</span></h2>'
                     f'<ol>{"".join(line(a) for a in g["actions"])}</ol></section>')
    parts.append(f'<div id="Plan">{plan_block(b)}</div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>IdleOn cards (new)</title><style>{CSS}</style></head><body><header><b>IdleOn cards</b> '
            f'<span class="s">save {E(b.get("snapshot"))}, {age} at build. Main goal: {E((b.get("main_goal") or {}).get("section", "none"))}</span>'
            f'<nav>{nav}</nav></header><main>{"".join(parts)}</main></body></html>')


if __name__ == '__main__':
    b = json.load(open(ROOT / 'plans' / 'brain.json'))
    (ROOT / 'plans' / 'cards_new.html').write_text(render(b))
    print(f"cards_new: {sum(len(c.get('actions') or []) for c in b['cards'].values())} lines, save {b.get('snapshot')}")
