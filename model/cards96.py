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

# Queue 97 (A: Zack T237): weekly boss + mini boss counters back on the cards. Owner per model/data_map.yaml (Autistastic).
BOSS_OWNER = 'Tastic'
MINI_MAX = {'Dilapidated_Slush': 10, 'Mutated_Mush': 8, 'Domeo_Magmus': 6, 'Demented_Spiritlord': 6}  # jobs.yaml (Toolbox misc.ts)


def _alert(raw, *path):
    """Toolbox alerts block in the parsed save; account._zack.alerts.account.<path>. None = not present."""
    node = raw.get('account') or {}
    for k in ('_zack', 'alerts', 'account') + path:
        if not isinstance(node, dict) or k not in node: return None
        node = node[k]
    return node


def boss_lines():
    """Weekly boss (rules only, tools/weekly_boss.py) + mini boss fights stored per boss, from the save via model/data.py."""
    from data import load, DataMissing
    sys.path.insert(0, str(ROOT / 'tools'))
    import weekly_boss
    base = {'sys_rank': -1, 'why': ''}
    out = []
    try:
        D = load(); raw = D.raw; D.system('weekly_boss')
    except DataMissing as e:
        return [dict(base, system='weekly_boss', gain_i=0, text=f'Weekly boss + mini bosses: DataMissing ({e})', page='systems/weekly_boss.html')]
    wb = _alert(raw, 'World 2', 'weeklyBosses')
    if wb is None and _alert(raw, 'General') is None:
        out.append(dict(base, system='weekly_boss', gain_i=0, text='Weekly boss: DataMissing (Toolbox alerts not in this save), check in game', page='systems/weekly_boss.html'))
    elif wb and wb.get('daily'):
        tr = wb.get('trophy') or {}
        sk = f" Best trophy run so far: {tr.get('bestSkulls', 0)} of {tr.get('maxSkulls', 5)} skulls." if tr else ''
        out.append(dict(base, system='weekly_boss', gain_i=0, text=weekly_boss.today_line() + '.' + sk,
                        why='Weekly boss, daily attempt not used yet (rules only, fan sheet rotation)', page='systems/weekly_boss.html'))
    mb = _alert(raw, 'General', 'etc', 'miniBosses')
    if mb is None:
        out.append(dict(base, system='world_bosses', gain_i=1, text='Mini bosses: DataMissing (stored fights not in this save), check in game', page='systems/world_bosses.html'))
    else:
        for i, m in enumerate(x for x in mb if x.get('unlocked')):
            nm = m['name'].replace('_', ' '); mx = MINI_MAX.get(m['name'])
            cnt = f"{m['current']}/{mx}" if mx else str(m['current'])
            act = 'RUN NOW, at max' if m.get('maxed') or (mx and m['current'] >= mx) else f"wait, next fight in {m.get('daysTillNext')}d"
            out.append(dict(base, system='world_bosses', gain_i=2 + i, text=f"{nm}: {cnt} fights stored, {act}",
                            why='Mini bosses, run only at max stored (Zack rule)', page='systems/world_bosses.html'))
    for l in out:  # no system page for these yet: plain text, never a broken link
        if not (ROOT / 'plans' / l['page']).exists(): l['page'] = ''
    return out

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
    cards[BOSS_OWNER] += boss_lines()
    goal = None
    try:   # queue 105 (T269): main goal from goalpick (mainpick when measured) + quick buys as Global to-dos (T267c)
        import goalpick as GP, mainpick as M
        gs = GP.status(); goal = {'goal': gs['goal'], 'target': gs['target'], 'basis': gs.get('basis')}
        for i, m in enumerate(gs.get('todos') or []):
            g = f"+{m['gain_pct']:g}% {m['stat']} on {m['char']}" if m.get('gain_pct') else (m.get('gain') or 'gain not measured')
            cards['Global'].append({'system': 'todo', 'sys_rank': -1, 'gain_i': i, 'text': f"To-do: {title(m['system'])}: {m['action']}",
                                    'why': f"quick buy, doable now: {g}", 'page': None})
    except Exception as e:
        print('main goal / to-dos skipped:', e)
    out = {'snapshot': L['snapshot'], 'account_stage': L['account_stage'], 'main_goal': goal, 'cards': []}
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


def A(page, text): return f'<a href="{E(page)}">{E(text)}</a>' if page else E(text)


def write_html(o):
    secs = []
    for c in o['cards']:
        li = ''
        for g in groups(c['lines']):
            if len(g) == 1:
                li += f'<li>{A(g[0]["page"], g[0]["text"])}<div class="w">{E(g[0]["why"])}</div></li>'
            else:
                sub = ''.join(f'<div>{E(l["text"].split(":", 1)[-1].strip())}</div>' for l in g)
                li += f'<li>{A(g[0]["page"], g[0]["text"].split(":", 1)[0])}, in this order:{sub}<div class="w">{E(g[0]["why"])}</div></li>'
        li = li or '<li class="m">Nothing to do before parking.</li>'
        p = c['park']
        park = (f'<div class="park"><b>{E(p["text"])}</b>' + (f', {E(p["switch"])}' if p['switch'] else '') + f'<div class="w">{E(p["why"])}</div></div>') if p else \
            ('' if c['who'] == 'Global' else '<div class="park m">No park pick in this save.</div>')
        secs.append(f'<section id="{E(c["who"])}"><h2>{E(c["who"])} <span class="m">{len(c["lines"])} moves</span></h2><ol>{li}</ol>{park}</section>')
    nav = ' · '.join(f'<a href="#{c["who"]}">{c["who"]}</a>' for c in o['cards'])
    (ROOT / 'plans' / 'cards96.html').write_text(
        f'<!doctype html><meta name=viewport content="width=device-width"><title>Cards</title><style>{CSS}</style><body>'
        f'<p>Save {E(o["snapshot"])} · account stage {E(o["account_stage"])} · <a href="readynow.html">Ready now</a> · <a href="systems/index.html">All systems</a></p>'
        + (f'<p><b>Main goal: {E(o["main_goal"]["goal"])}</b>: {E(o["main_goal"]["target"])} <span class="m">({E(o["main_goal"]["basis"])})</span></p>' if o.get('main_goal') else '')
        + f'<p>{nav}</p>{"".join(secs)}')


def write_md(o):
    L = [f'# Cards (queue 96), save {o["snapshot"]}, account stage {o["account_stage"]}']
    if o.get('main_goal'): L.append(f'Main goal: {o["main_goal"]["goal"]}: {o["main_goal"]["target"]} ({o["main_goal"]["basis"]})')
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
