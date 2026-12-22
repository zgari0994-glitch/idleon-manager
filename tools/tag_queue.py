#!/usr/bin/env python3
"""Tag queue: every transcript that has no tag file yet (T260, A: Zack 2026-12-20).

Why: tag_priority.csv was a one-time list (326 rows) and never grew, so every
transcript the video watch added after it sat untagged with nothing tracking it.
This rebuilds the queue from the files themselves, so it can't drift:
  waiting = sources/creators/*/transcripts/*.txt with no matching
            sources/creators/<creator>/tags/<video_id>.csv

Writes sources/creators/tag_queue.csv (newest first) and prints a one-line count.
Tagging is automatic since T272: the daily video watch does it (spec: handoff/tagging_spec.md).
Run after any transcript is added (the video watch runs it before committing).
"""
import csv, glob, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = os.path.join(ROOT, 'sources', 'creators')
OUT = os.path.join(SRC, 'tag_queue.csv')
COLS = ['creator', 'date', 'video_id', 'title', 'duration_min', 'type', 'file']


def header(path):
    h = {}
    with open(path, encoding='utf-8', errors='replace') as f:
        for line in f:
            line = line.rstrip('\n')
            if line == '---': break
            if ':' in line:
                k, v = line.split(':', 1); h[k.strip()] = v.strip()
    return h


def main():
    rows = []
    for p in glob.glob(os.path.join(SRC, '*', 'transcripts', '*.txt')):
        creator = p.split(os.sep)[-3]
        name = os.path.basename(p)[:-4]
        date, vid = (name.split('_', 1) if name.startswith('nodate_') else (name[:10], name[11:]))
        if os.path.exists(os.path.join(SRC, creator, 'tags', vid + '.csv')): continue
        h = header(p)
        rows.append({'creator': creator, 'date': h.get('date') or date, 'video_id': vid,
                     'title': h.get('title', ''), 'duration_min': h.get('duration_min', ''),
                     'type': h.get('type', ''), 'file': os.path.relpath(p, ROOT)})
    rows.sort(key=lambda r: (r['date'][:1].isdigit(), r['date'], r['video_id']), reverse=True)   # dated newest first, nodate last
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
    by = {}
    for r in rows: by[r['creator']] = by.get(r['creator'], 0) + 1
    mins = sum(float(r['duration_min'] or 0) for r in rows)
    print(f"tag queue: {len(rows)} waiting ({', '.join(f'{k} {v}' for k, v in sorted(by.items()))}), {mins:.0f} min of video")


if __name__ == '__main__':
    sys.exit(main())
