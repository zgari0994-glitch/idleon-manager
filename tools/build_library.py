"""World > system > page library for Obsidian (T271). Free, no judgment here:
- brain/worlds/W1.md ... Account-wide.md: one note per world linking its systems.
- the CLAIMS block at the bottom of every page that has a written guide (frontmatter guide_written): every tagged creator
  claim with creator, video, time, date. Claims are never edited; only the guide above them is Claude's.
Runs when tags land (.github/workflows/tag-queue.yml) and by hand: python3 tools/build_library.py"""
import json, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent; SYS = R / 'brain/systems'; W = R / 'brain/worlds'; W.mkdir(exist_ok=True)
C0, C1 = '<!-- CLAIMS:START (tools/build_library.py rewrites this block) -->', '<!-- CLAIMS:END -->'
WHO = {'griffybit': 'Griffy', 'pulseidle': 'Pulse', 'nocturne': 'Nocturne', 'will309': 'Will309'}
G = json.load(open(R / 'model/guidance.json'))
for page, tag in {'spelunk': 'spelunking', 'caverns': 'hole', 'meals': 'cooking', 'cog_board': 'construction', 'lab_jewels': 'lab', 'lab_chips': 'lab', 'trapping': 'traps'}.items(): G.setdefault(page, G.get(tag, []))      # page name differs from the tag
pages = {p.stem: p for p in SYS.glob('*.md') if not p.stem.startswith('_') and p.stem != 'README'}
# pages whose Toolbox path has no world: the world they are played in (same split as cards_new.GLOBAL_WORLD)
WORLD = {'W1': 'anvil statues post_office poppy bubba owl quests', 'W2': 'weekly_boss dungeons snail_mail colo_scores',
         'W3': 'trapping shrines cog_board', 'W4': '', 'W5': 'palette', 'W6': '', 'W7': 'dancing_coral divinity_coral_kid'}
WORLD = {s: w for w, v in WORLD.items() for s in v.split()}
worlds, broken = {}, []
for s, p in sorted(pages.items()):
    t = p.read_text()
    m = re.search(r'^world: (\S+)', t, re.M) or re.search(r'^- Toolbox: world-(\d)', t, re.M)
    w = WORLD.get(s, 'Account-wide') if not m else m[1] if m[1].startswith('W') else f'W{m[1]}'
    gw = re.search(r'^guide_written: (\S+)', t, re.M)
    worlds.setdefault(w, []).append((s, bool(gw), len(G.get(s, []))))
    if not gw: continue
    seen, rows = set(), []
    for x in sorted(G.get(s, []), key=lambda x: x['date'] or '0', reverse=True):
        k = re.sub(r'\W+', ' ', x['say'].lower()).strip()
        if k in seen: continue
        seen.add(k); rows.append(x)
    new = sum((x['date'] or '') > gw[1] for x in rows)
    head = [C0, f"## Every creator claim ({len(rows)}, newest first)", *([f"**{new} claims are newer than the guide above: recheck it.**"] if new else [])]
    body, yr = [], None
    for x in rows:
        y = x['date'][:4] if x['date'][:2] == '20' else 'No date (never beats a dated claim)'
        if y != yr: body.append(f"### {y}"); yr = y
        v, tm = x['vid'], x['t'] or '0:0'
        try: sec = sum(int(a) * 60 ** i for i, a in enumerate(reversed(tm.split('.')[0].split(':'))))
        except ValueError: sec = 0
        body.append(f"- {x['say'].strip()} ({WHO.get(x['who'], x['who'])}{' ' + x['date'] if y[:2] == '20' else ''}, [{v} {tm}](https://youtu.be/{v}?t={sec}))")
    t = re.sub(re.escape(C0) + '.*?' + re.escape(C1) + '\n?', '', t, flags=re.S).rstrip() + '\n\n' + '\n'.join(head + body + [C1]) + '\n'
    p.write_text(t)
    broken += [f'{s} -> {l}' for l in re.findall(r'\[\[([^\]|#]+)', t.split(C0)[0]) if l not in pages]
for w, xs in worlds.items():
    (W / f'{w}.md').write_text(f"---\nname: {w}\n---\n# {w}\n\n" + '\n'.join(f"- [[{s}]]{'' if g else ' (guide not written yet)'}, {n} claims" for s, g, n in xs) + '\n')
(R / 'brain/Library.md').write_text('---\nname: library-home\n---\n# IdleOn library\n\n' + '\n'.join(f"- [[{w}]] ({len(worlds[w])} systems)" for w in sorted(worlds, key=lambda w: (w == 'Account-wide', w))) + '\n')
print({w: len(x) for w, x in worlds.items()}, '| guides written:', sum(g for x in worlds.values() for _, g, _ in x), '| broken links:', broken or 'none')
