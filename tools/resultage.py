"""Result age (T97, queue 57, PLAN 5.2 A: Zack T94): results show with the save they ran on and how much older it is
than the latest save; never hidden as pending for age alone. Snapshot ids are YYYYMMDDTHHMM (UTC)."""
import datetime as dt, json, pathlib


def note(snap, latest):
    """'' when the result is on the latest save, else ' (save X, Nh older than latest)'."""
    if not snap or snap == latest: return ''
    try:
        p = lambda x: dt.datetime.strptime(x[:13], '%Y%m%dT%H%M')
        h = (p(latest) - p(snap)).total_seconds() / 3600
        age = f'{round(h / 24)}d' if h >= 48 else f'{round(h)}h'
    except ValueError: age = 'age unknown'
    return f' (save {snap}, {age} older than latest)'


def wrap(out, root, name):
    """Prefix a plan block with the age note when its result file is from an older save."""
    root = pathlib.Path(root)
    f = root / 'results' / 'corgan' / name
    j = json.loads(f.read_text()) if f.exists() else {}
    n = note(j.get('snapshot'), (root / 'snapshots' / 'LATEST').read_text().strip())
    return f'Older result{n}:\n{out}' if n else out
