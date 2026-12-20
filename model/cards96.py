"""Queue 96 step 2 (d): card writer (docs/spec-96.md 'Daily cards', A: Zack T236).
Reads plans/layers.json (systems already sorted most-behind first) + plans/brain.json (park, switch).
Per character in creation order, then Global: block 4 moves only, most-behind system first, then brain's gain order
within a system. Each line = the move + a few words why (system + stage gap, then brain's short why) + link to its
system page. Ends with park spot + switch time. Nothing from blocks 1-3 or 5 on a card except that short why.
Run: python3 model/cards96.py -> plans/cards96.json + plans/cards96.html + plans/cards96.md"""
import json, html, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from tbhelp import ROOT

ORDER = ['Zemo', 'Cat', 'Ticles', 'Tastic', 'Bish', 'Tacular', 'Totle', 'Matic', 'Naut', 'Topher', 'Tachio', 'Global']


def gap_words(b):
    if not b.get('rated'): return 'not rated'
    g = b.get('stage_gap') or 0
    return f'{g} stage{"s" if g != 1 else ""} behind' if g > 0 else 'on pace'


def title(k): return k.replace('_', ' ').title()


def build():
    L = json.load(open(ROOT / 'plans' / 'layers.json'))
    B = json.load(open(ROOT / 'plans' / 'brain.json'))
    cards = {n: [] for n in ORDER}
    for si, s in enumerate(L['systems']):
        for gi, st in enumerate(s['steps']):
            who = st.get('who') if st.get('who') in cards else 'Global'
            short = (st.get('why') or '').strip()
            txt = re.sub(r'^([^:]+:\s*)\d+\.\s+', r'\1', st['text'])  # 'Grimoire: 1. X' -> 'Grimoire: X'
            cards[who].append({'system': s['key'], 'sys_rank': si, 'gain_i': gi, 'text': txt,
                               'why': f"{title(s['key'])}, {gap_words(s['behind'])}" + (f": {short}" if short else ''),
                               'page': f"systems/{s['key']}.html"})
    out = {'snapshot': L['snapshot'], 'account_stage': L['account_stage'], 'cards': []}
    for n in ORDER:
        lines = sorted(cards[n], key=lambda x: (x['sys_rank'], x['gain_i']))
        p = (B['cards'].get(n) or {}).get('park') or {}
        park = None
        if p:
            sw = p.get('good_until') or (f"switch in about {p['switch_hours']}h" if p.get('switch_hours') else '')
            park = {'text': p.get('text'), 'switch': sw, 'why': p.get('why')}
        out['cards'].append({'who': n, 'lines': lines, 'park': park})
    json.dump(out, open(ROOT / 'plans' / 'cards96.json', 'w'), indent=1)
    write_html(out); write_md(out)
    return out


def groups(lines):
    """Consecutive lines with the same system and why = one numbered move with sub-steps (why shown once)."""
    out = []
    for l in lines:
        if out and out[-1][0]['system'] == l['system'] and out[-1][0]['why'] == l['why']: out[-1].append(l)
        else: out.append([l])
    return out


CSS = ('body{font:15px system-ui;max-width:760px;margin:auto;padding:12px;background:#111;color:#eee}a{color:#8cf;text-decoration:none}'
       'section{margin:14px 0;padding:10px;background:#1a1a1a;border-radius:10px}h2{margin:0 0 6px}li{margin:6px 0}'
       '.w{color:#999;font-size:13px}.park{margin-top:8px;padding:8px;background:#16263a;border-radius:8px}.m{color:#888}')


def E(x): return html.escape(str(x or ''))


def write_html(o):
    secs = []
    for c in o['cards']:
        li = ''
        for g in groups(c['lines']):
            if len(g) == 1:
                li += f'<li><a href="{E(g[0]["page"])}">{E(g[0]["text"])}</a><div class="w">{E(g[0]["why"])}</div></li>'
            else:
                sub = ''.join(f'<div>{E(l["text"].split(":", 1)[-1].strip())}</div>' for l in g)
                li += f'<li><a href="{E(g[0]["page"])}">{E(g[0]["text"].split(":", 1)[0])}</a>, in this order:{sub}<div class="w">{E(g[0]["why"])}</div></li>'
        li = li or '<li class="m">Nothing to do before parking.</li>'
        p = c['park']
        park = (f'<div class="park"><b>{E(p["text"])}</b>' + (f', {E(p["switch"])}' if p['switch'] else '') + f'<div class="w">{E(p["why"])}</div></div>') if p else \
            ('' if c['who'] == 'Global' else '<div class="park m">No park pick in this save.</div>')
        secs.append(f'<section id="{E(c["who"])}"><h2>{E(c["who"])} <span class="m">{len(c["lines"])} moves</span></h2><ol>{li}</ol>{park}</section>')
    nav = ' · '.join(f'<a href="#{c["who"]}">{c["who"]}</a>' for c in o['cards'])
    (ROOT / 'plans' / 'cards96.html').write_text(
        f'<!doctype html><meta name=viewport content="width=device-width"><title>Cards</title><style>{CSS}</style><body>'
        f'<p>Save {E(o["snapshot"])} · account stage {E(o["account_stage"])} · <a href="systems/index.html">All systems</a></p><p>{nav}</p>{"".join(secs)}')


def write_md(o):
    L = [f'# Cards (queue 96), save {o["snapshot"]}, account stage {o["account_stage"]}']
    for c in o['cards']:
        L.append(f'\n## {c["who"]}')
        gs = groups(c['lines'])
        for i, g in enumerate(gs, 1):
            if len(g) == 1: L.append(f'{i}. {g[0]["text"]} ({g[0]["why"]})')
            else: L.append(f'{i}. {g[0]["text"].split(":", 1)[0]}, in this order: ' + '; '.join(l['text'].split(':', 1)[-1].strip() for l in g) + f' ({g[0]["why"]})')
        if not gs: L.append('Nothing to do before parking.')
        p = c['park']
        if p: L.append(f'Park: {p["text"]}' + (f', {p["switch"]}' if p['switch'] else ''))
    (ROOT / 'plans' / 'cards96.md').write_text('\n'.join(L) + '\n')


if __name__ == '__main__':
    o = build()
    for c in o['cards']: print(c['who'], len(c['lines']), 'moves', '| park:', (c['park'] or {}).get('text'))
