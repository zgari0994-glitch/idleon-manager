"""Achievement planner (step B, Zack 2026-11-29): open count achievements read live from the save -> scored tasks.
Source: account.achievements (Toolbox parser): name, completed, currentQuantity, progressTarget, rewards.
Time to finish is not in the save: minutes are my read from the size of the gap (kill counts = long grinds, overnight pool).
Run: python3 model/achievements.py  (prints the open list, writes nothing)"""
import gzip, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAVE = (ROOT / 'snapshots' / 'LATEST').read_text().strip()


def short(n):
    n = float(n or 0)
    for d, s in ((1e12, 'T'), (1e9, 'B'), (1e6, 'M'), (1e3, 'K')):
        if abs(n) >= d: return f"{n / d:.3g}{s}"
    return f"{n:,.0f}"


def _p():
    return json.load(gzip.open(ROOT / 'snapshots' / SAVE / 'tb_parsed.json.gz'))


def open_rows(p=None):
    p = p or _p(); out = []
    for x in p['account'].get('achievements') or []:
        if x.get('completed') or not x.get('progressTarget'): continue
        cur, tgt = x.get('currentQuantity') or 0, x['progressTarget']
        if cur >= tgt: continue
        rew = [r.replace('_', ' ').strip() for r in x.get('rewards') or [] if r]
        if not rew: continue
        name = x['name'].replace('_', ' ')
        if 'FILLER' in name.upper(): continue
        left = tgt - cur
        killish = bool(re.search(r'kill|defeat|slay', ' '.join([name] + [str(x.get(k, '')) for k in ('desc', 'description')]), re.I)) or left >= 1e5
        mins = 480 if left >= 1e5 else 60 if left >= 50 else 5
        big = any(re.search(r'talent pt|%|class exp|multikill|drop', r, re.I) for r in rew)
        out.append({'name': name, 'cur': cur, 'target': tgt, 'left': left, 'pct': cur / tgt, 'rewards': rew, 'minutes': mins,
                    'overnight': mins >= 480 and killish, 'kind': 'multiplier' if big else 'qol'})
    out.sort(key=lambda r: (r['kind'] != 'multiplier', -r['pct']))
    return out


def tasks():
    """Scorer rows (model/score.py dynamic). Owner = the achievements owner (score.owner_of), else every character."""
    T = []
    for r in open_rows()[:25]:
        T.append({'id': f"ach:{r['name']}", 'section': 'Achievements', 'minutes': r['minutes'], 'kind': r['kind'],
                  'overnight': r['overnight'],
                  'task': f"Achievement {r['name']}: {short(r['cur'])} / {short(r['target'])} (pays {', '.join(r['rewards'])})",
                  'why': 'a long grind that fills the night' if r['overnight'] else 'close to done' if r['pct'] > .9 else 'cheap permanent bonus',
                  'src': 'save account.achievements; time = my read'})
    return T


if __name__ == '__main__':
    for r in open_rows():
        print(f"{r['pct'] * 100:5.1f}% {r['name']}: {short(r['cur'])} / {short(r['target'])} -> {', '.join(r['rewards'])} [{r['kind']}, ~{r['minutes']}m{', overnight' if r['overnight'] else ''}]")
