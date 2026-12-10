"""Lever map join (queue 60b, Thread 109).

levers.json (runner, corgan stat trees) lists every source term per stat x character.
upgrades.json (runner upgrade-order job) lists each upgrade's level, max level and next cost.
They run in separate jobs, so the join happens here on the manager side (my read).
Match = lever system label -> upgrades system key, then normalized name after the
"Label: " prefix (or the upgrade key, e.g. StampA28). No match = no upgrade info, never guessed.
"""
import gzip, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# lever system label -> upgrades.json system key
SYS = {
    "Stamps": "stamps", "Alchemy bubbles": "bubbles", "Alchemy vials": "vials",
    "Post office": "post_office", "Prayers": "prayers", "Star Signs": "star_signs",
    "Arcade": "arcade", "Salt lick": "salt_lick", "Sigils": "sigils",
    "Atom collider": "atom_collider", "Anvil": "anvil", "Forge": "forge", "Bribes": "bribes",
    "Hat rack": "hat_rack", "Cape vine": "cape_vine", "Tome": "tome", "Gallery": "gallery",
    "Menagerie": "menagerie", "Zenith market": "zenith_market",
    "Legend talents": "legend_talents", "Equinox": "equinox", "Beanstalk": "beanstalk",
    "Emperor": "emperor", "Gaming": "gaming", "Gaming superbits": "gaming",
    "Summoning": "summoning", "Summoning win bonus": "summoning_battles",
    "Islands": "islands", "Owl": "owl", "Kangaroo": "kangaroo", "Bubba": "bubba",
    "Tesseract": "tesseract", "Grimoire": "grimoire", "Breeding": "breeding",
    "Compass": "compass",
}

def _norm(s):
    s = re.sub(r"\s*\(#\d+\)\s*$", "", s or "")       # "BIG MUSCLE (#0)" -> "BIG MUSCLE"
    s = re.sub(r"^\s*\+?x?%?\s*", "", s)                 # "+x% Total Accuracy" -> "Total Accuracy"
    return re.sub(r"[^a-z0-9]", "", s.lower())

def _load(p):
    b = open(p, "rb").read()
    return json.loads(gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b)

def _index(upgrades):
    idx = {}
    for sysk, v in (upgrades.get("systems") or {}).items():
        m = {}
        for r in (v.get("rows") or []) + [x for x in (v.get("locked") or []) if isinstance(x, dict)]:
            for k in (r.get("name"), r.get("key")):
                if k:
                    m.setdefault(_norm(k), r)
        idx[sysk] = m
    return idx

def _match(term, m):
    t = term.get("term") or ""
    cands = [t.split(":", 1)[1] if ":" in t else t]
    key = re.match(r"([A-Za-z]+[A-Z]\d+)\b", t)  # StampA28 Lv62 -> StampA28
    if key:
        cands.append(key.group(1))
    for c in cands:
        r = m.get(_norm(c))
        if r:
            return r
    return None

def join(levers, upgrades):
    """Adds term['upgrade'] = {level, max_level, maxed, cost, cost_currency} where matched.
    Returns (matched, mappable) counts."""
    idx = _index(upgrades)
    hit = tot = 0
    for st in (levers.get("stats") or levers).values():
        if not (isinstance(st, dict) and "terms" in st):
            continue
        for t in st["terms"]:
            m = idx.get(SYS.get(t.get("system")))
            if not m:
                continue
            tot += 1
            r = _match(t, m)
            if r:
                hit += 1
                lv, mx = r.get("level"), r.get("max_level")
                t["upgrade"] = {"level": lv, "max_level": mx,
                                "maxed": bool(mx) and lv is not None and lv >= mx,
                                "cost": r.get("cost"), "cost_currency": r.get("cost_currency")}
    return hit, tot

def load(account="zack"):
    base = ROOT if account == "zack" else os.path.join(ROOT, "accounts", account)
    lp = os.path.join(base, "results/corgan/levers.json")
    up = os.path.join(base, "results/corgan/upgrades.json")
    lv = _load(lp)
    if os.path.exists(up):
        u = _load(up)
        if u.get("snapshot") and lv.get("snapshot") and u["snapshot"] != lv["snapshot"]:
            lv["upgrade_note"] = f"upgrade info from save {u['snapshot']}, levers from {lv['snapshot']}"
        lv["upgrade_join"] = join(lv, u)
    return lv
