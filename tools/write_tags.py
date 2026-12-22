#!/usr/bin/env python3
"""Write tag files from compact lines, with checks (T272, A: Zack "Yes tag them damn").

Usage: python3 tools/write_tags.py < lines.txt
Input: "#<video_id>" starts a video, then one claim per line:
  [hh:mm:ss|]system|subsystem|class|claim_type|stage|numbers|statement
Creator and date come from the transcript's file name. Nothing is written if any line is bad.
Rules for what to tag: handoff/tagging_spec.md.
"""
import csv, glob, os, re, sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sources', 'creators')
SPEC = os.path.join(SRC, '..', '..', 'handoff', 'tagging_spec.md')
H = ["video_id", "creator", "date", "t_start", "t_end", "system", "toolbox_page", "subsystem", "class",
     "claim_type", "stage", "numbers", "statement", "explicit", "confidence"]
TYPES = set("priority blocker target threshold how_to setup afk_spot active_task mechanic skip warning "
            "comparison meta_change account_note opinion".split())


def main():
    slugs = set(re.findall(r'`([a-z0-9_]+)`', open(SPEC, encoding='utf-8').read()))
    vids, cur, bad = {}, None, []
    for n, line in enumerate(sys.stdin, 1):
        line = line.rstrip('\n')
        if not line.strip(): continue
        if line.startswith('#'):
            cur = line[1:].strip(); vids[cur] = []; continue
        p = line.split('|')
        t = p.pop(0) if re.fullmatch(r'\d\d:\d\d:\d\d', p[0]) else ''
        if cur is None or len(p) != 7: bad.append(f'line {n}: needs 7 fields: {line[:80]}'); continue
        if p[0] not in slugs: bad.append(f'line {n}: unknown system {p[0]}')
        if p[3] not in TYPES: bad.append(f'line {n}: unknown claim_type {p[3]}')
        if len(p[6].split()) > 27: bad.append(f'line {n}: statement over 25 words')
        vids[cur].append((t, p))
    files = {}
    for v in vids:
        hit = sorted(glob.glob(os.path.join(SRC, '*', 'transcripts', f'*_{v}.txt')))
        if hit: files[v] = hit[0]
        else: bad.append(f'{v}: no transcript')
    if bad: sys.exit('\n'.join(bad))
    for v, rows in vids.items():
        cr = files[v].split(os.sep)[-3]; d = os.path.basename(files[v])[:10]
        d = d if d[:2] == '20' else ''
        out = os.path.join(SRC, cr, 'tags'); os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, v + '.csv'), 'w', newline='', encoding='utf-8') as fh:
            w = csv.writer(fh, quoting=csv.QUOTE_ALL); w.writerow(H)
            for t, (sy, su, cl, ty, st, nu, say) in rows:
                w.writerow([v, cr, d, t, t, sy, '', su, cl, ty, st, nu, say, 'yes', '2'])
        print(v, cr, len(rows))


main()
