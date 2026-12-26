"""Commit the video watch's staged transcripts (T274, A: Zack 2026-12-26 "Do the folder fix").
The scheduled watch can't push, so it writes to the channel's shared folder:
  /mnt/project-files/idleon-transcripts/pending/<folder>/<YYYY-MM-DD>_<videoId>.txt
  /mnt/project-files/idleon-transcripts/pending/<folder>/index_rows.csv  (index.csv columns, with header)
This copies new transcripts into sources/creators/<folder>/transcripts/, appends new rows to
sources/creators/<folder>/index.csv, rebuilds the transcript index, commits to main and pushes.
Pending files are deleted only after a successful push. Any failure leaves pending/ untouched.
  python3 tools/ingest_pending.py            # do it (run from a clean checkout of main)
  python3 tools/ingest_pending.py --dry-run  # report only, change nothing
"""
import csv, glob, io, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PENDING = os.environ.get('PENDING_DIR', '/mnt/project-files/idleon-transcripts/pending')
FOLDERS = ['griffybit', 'pulseidle', 'nocturne', 'will309', 'lavaflame2']
HEADER = ['video_id', 'date', 'title', 'duration_min', 'type', 'captions', 'words', 'coverage', 'max_gap_s', 'status']


def git(*a):
    return subprocess.run(['git', '-C', ROOT, *a], check=True, capture_output=True, text=True).stdout.strip()


def read_rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        return [r for r in csv.reader(f) if r and any(c.strip() for c in r)]


def plan():
    """Work out what is new, per folder. Touches nothing."""
    out = []
    for folder in FOLDERS:
        pdir = os.path.join(PENDING, folder)
        if not os.path.isdir(pdir):
            continue
        cdir = os.path.join(ROOT, 'sources', 'creators', folder)
        tdir = os.path.join(cdir, 'transcripts')
        have_ids = {os.path.basename(f)[:-4].split('_', 1)[-1] for f in glob.glob(os.path.join(tdir, '*.txt'))}
        new_txt, dup_txt = [], []
        for f in sorted(glob.glob(os.path.join(pdir, '*.txt'))):
            name = os.path.basename(f)
            vid = name[:-4].split('_', 1)[-1]
            (dup_txt if os.path.exists(os.path.join(tdir, name)) or vid in have_ids else new_txt).append(f)
        rows_path = os.path.join(pdir, 'index_rows.csv')
        rows, new_rows, dup_rows = [], [], []
        if os.path.exists(rows_path):
            rows = read_rows(rows_path)
            if rows and rows[0][0] == 'video_id':
                rows = rows[1:]
            idx = os.path.join(cdir, 'index.csv')
            have_rows = {r[0] for r in read_rows(idx)[1:]} if os.path.exists(idx) else set()
            for r in rows:
                (dup_rows if r[0] in have_rows or r[0] in {x[0] for x in new_rows} else new_rows).append(r)
        if new_txt or dup_txt or rows:
            out.append(dict(folder=folder, cdir=cdir, tdir=tdir, new_txt=new_txt, dup_txt=dup_txt,
                            rows_path=rows_path, rows=rows, new_rows=new_rows, dup_rows=dup_rows))
    return out


def apply(p):
    os.makedirs(p['tdir'], exist_ok=True)
    for f in p['new_txt']:
        shutil.copy2(f, os.path.join(p['tdir'], os.path.basename(f)))
    if p['new_rows']:
        idx = os.path.join(p['cdir'], 'index.csv')
        fresh = not os.path.exists(idx)
        if not fresh:
            with open(idx, 'rb') as f:
                f.seek(0, 2)
                if f.tell():
                    f.seek(-1, 2)
                    needs_nl = f.read(1) != b'\n'
                else:
                    needs_nl, fresh = False, True
        with open(idx, 'a', newline='', encoding='utf-8') as f:
            if not fresh and needs_nl:
                f.write('\n')
            w = csv.writer(f, lineterminator='\n')
            if fresh:
                w.writerow(HEADER)
            w.writerows(p['new_rows'])


def clean(p):
    for f in p['new_txt'] + p['dup_txt']:
        os.remove(f)
    if os.path.exists(p['rows_path']):
        done = {tuple(r) for r in p['rows']}
        left = [r for r in read_rows(p['rows_path']) if r[0] != 'video_id' and tuple(r) not in done]
        if left:  # rows the watch added while we ran: keep them for next time
            with open(p['rows_path'], 'w', newline='', encoding='utf-8') as f:
                csv.writer(f, lineterminator='\n').writerows([HEADER] + left)
        else:
            os.remove(p['rows_path'])


def main():
    dry = '--dry-run' in sys.argv
    plans = plan()
    n = sum(len(p['new_txt']) for p in plans)
    for p in plans:
        print(f"{p['folder']}: {len(p['new_txt'])} new transcripts, {len(p['dup_txt'])} already in repo, "
              f"{len(p['new_rows'])} new index rows, {len(p['dup_rows'])} rows already there")
    if not plans:
        print('nothing pending')
        return
    if dry:
        return
    if git('rev-parse', '--abbrev-ref', 'HEAD') != 'main' or git('status', '--porcelain', '--untracked-files=no'):
        sys.exit('stop: run from a clean checkout of main')
    git('pull', '--ff-only', 'origin', 'main')
    plans = plan()  # recheck against the freshly pulled repo
    n = sum(len(p['new_txt']) for p in plans)
    if not any(p['new_txt'] or p['new_rows'] for p in plans):
        print('nothing new after pull; pending/ left as is')
        return
    try:
        for p in plans:
            apply(p)
        subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'transcript_index.py'), 'build'], check=True)
        changed = [p['cdir'] for p in plans if p['new_txt'] or p['new_rows']]
        git('add', *changed, os.path.join(ROOT, 'sources', 'creators', 'transcript_index.json.gz'))
        who = ', '.join(p['folder'] for p in plans if p['new_txt'] or p['new_rows'])
        msg = f'Watch: add {n} transcripts ({who})'
        git('commit', '-m', msg + '\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>')
        for i in range(4):
            r = subprocess.run(['git', '-C', ROOT, 'push', 'origin', 'main'], capture_output=True, text=True)
            if r.returncode == 0:
                break
            subprocess.run(['git', '-C', ROOT, 'pull', '--rebase', 'origin', 'main'], capture_output=True, text=True)
        else:
            raise RuntimeError('push failed: ' + r.stderr.strip()[-500:])
    except Exception as e:
        print(f'FAILED, pending/ left as is: {e}', file=sys.stderr)
        sys.exit(1)
    for p in plans:
        clean(p)
    print(f'Committed {n} transcripts ({git("rev-parse", "--short", "HEAD")})')


if __name__ == '__main__':
    main()
