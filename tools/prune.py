#!/usr/bin/env python3
"""Keep the repo fresh (Zack 2026-12-02): runs every pull, before the commit.
Snapshots: keep the last 8 days (growth rates + weekly review need them), never older. plans/: only the latest
save's outputs (talents_* kept 8 days for talent diffs). Old data can't sit next to new data and get grabbed by mistake.
Everything removed stays in git history and the archive-2026-12-02 branch."""
import datetime as dt, re, shutil
from pathlib import Path
R = Path(__file__).resolve().parent.parent
L = (R / 'snapshots' / 'LATEST').read_text().strip()
ts = lambda s: dt.datetime.strptime(s[:13], '%Y%m%dT%H%M')
cut = ts(L) - dt.timedelta(days=8)
gone = []
H = R / 'state' / 'review_history'
for d in (R / 'snapshots').iterdir():
    if d.is_dir() and re.match(r'\d{8}T\d{4}$', d.name) and ts(d.name) < cut:
        rv = d / 'review.json.gz'  # T239 (A: Zack "A"): AutoReview kept 30 days for the block 1 time trend
        if rv.exists(): H.mkdir(parents=True, exist_ok=True); shutil.copy2(rv, H / f'{d.name}.json.gz')
        shutil.rmtree(d); gone.append(d.name)
for f in (H.iterdir() if H.exists() else []):
    if ts(f.name) < ts(L) - dt.timedelta(days=30): f.unlink(); gone.append(f.name)
for f in (R / 'plans').iterdir():
    m = re.search(r'(\d{8}T\d{4})', f.name)
    if not m or m.group(1) == L: continue
    if f.name.startswith('talents_') and ts(m.group(1)) >= cut: continue
    f.unlink(); gone.append(f.name)
print(f'prune: kept save {L} (+8 days of snapshots, 30 days of AutoReview), removed {len(gone)}')
