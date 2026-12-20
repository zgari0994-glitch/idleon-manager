"""Queue 103 (T254, A: Zack 12-20 "Approved"): newest on-demand stat engine result + its save age.
The stat engine runs only when Zack asks (PLAN 4, queue 15/30), so its files can be old: every reader shows the age, never hides it."""
import json, datetime as dt
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent


def _t(s):
    try: return dt.datetime.strptime(s, '%Y%m%dT%H%M')
    except Exception: return None


def latest():
    best = None
    for p in (ROOT / 'results' / 'statengine').glob('*.json'):
        try: d = json.loads(p.read_text())
        except Exception: continue
        if best is None or str(d.get('ran_utc', '')) > str(best['ran_utc']):
            best = {'file': p.name, 'save': d.get('snapshot'), 'ran_utc': str(d.get('ran_utc', '')), 'engine': d.get('engine'),
                    'ask': d.get('on_demand') or 'all characters (cards run)'}
    if not best: return None
    lt = (ROOT / 'snapshots' / 'LATEST'); latest_save = lt.read_text().strip() if lt.exists() else None
    a, b = _t(best['save'] or ''), _t(latest_save or '')
    best['latest_save'] = latest_save; best['age_days'] = round((b - a).total_seconds() / 86400, 1) if a and b else None
    return best


def line():
    s = latest()
    if not s: return 'Stat engine: no results yet (on demand only, ask for it).'
    age = f"{s['age_days']:g} days older than the latest save" if s['age_days'] else 'on the latest save'
    stale = ', STALE: ask to rerun before using it' if (s['age_days'] or 0) >= 1 else ''
    return f"Stat engine: last run {s['ran_utc'][:10]} on save {s['save']} ({age}{stale}). On demand only."


if __name__ == '__main__': print(line())
