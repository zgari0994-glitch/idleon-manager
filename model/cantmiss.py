"""Can't-miss dailies (brain/cant_miss.yaml), counts read live. Lifted out of cards3.py for checklist.py (step B 2026-11-29).
Done-state of Boops / weekly boss isn't in the save, so those stay as one 'check in game' style line until done."""
import gzip, json, subprocess
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
SAVE = (ROOT / 'snapshots' / 'LATEST').read_text().strip()
CM = yaml.safe_load(open(ROOT / 'brain' / 'cant_miss.yaml')) or []


def item_count(code):
    d = json.load(gzip.open(ROOT / 'snapshots' / SAVE / 'raw.json.gz')); d = d.get('data', d)
    L = lambda k: json.loads(d[k]) if isinstance(d.get(k), str) else (d.get(k) or [])
    tot = sum(q for x, q in zip(L('ChestOrder'), L('ChestQuantity')) if x == code)
    for c in range(11): tot += sum(q for x, q in zip(L(f'InventoryOrder_{c}'), L(f'ItemQTY_{c}')) if x == code)
    return int(tot)


def cant_miss(name):
    out = []
    for c in CM:
        if c['owner'] != name: continue
        extra = ''
        if c.get('super_left'):
            ch = [x for x in json.load(gzip.open(ROOT / 'snapshots' / SAVE / 'tb_parsed.json.gz'))['characters'] if x.get('name') == name]
            n = (ch[0].get('superTalentLeftToSpend') or 0) if ch else 0
            if n <= 0: continue
            extra = f" ({n} unspent)"
        if c.get('weekly_boss'):
            out.append(subprocess.run(['python3', str(ROOT / 'tools' / 'weekly_boss.py'), '--today'], capture_output=True, text=True).stdout.strip() + f". Why: {c['why']}"); continue
        if c.get('item'):
            n = item_count(c['item'])
            if n >= c.get('target', 0): continue
            extra = f" ({n} of {c['target']})"
        out.append(f"{c['text']}{extra}. Why: {c['why']}")
    return out
