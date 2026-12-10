"""Lever map join (queue 60b, Thread 109).

levers.json (runner, corgan stat trees) lists every source term per stat x character.
upgrades.json (runner upgrade-order job) lists each upgrade's level, max level and next cost.
They run in separate jobs, so the join happens here on the manager side (my read).
Match = lever system label -> upgrades system key, then (Thread 110) leaf name / key
(StampA28), notes (kazam bubble 13), deepest named
parent on the path (Level/Base pieces), then exact effect text. No match = no upgrade info, never guessed.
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
            if sysk == "breeding" and str(r.get("key", "")).startswith("shiny_") and r.get("name"):
                m["shiny" + _norm(r["name"])] = r   # Thread 112: pet name is shared by shiny_ and breed_ rows
        idx[sysk] = m
    return idx

_BUB = {"power": "power", "quicc": "quicc", "high-iq": "high-iq", "highiq": "high-iq", "kazam": "kazam"}

def _effect_index(m):
    """Effect text -> row, for vials/bubbles that corgan names by effect (Thread 110).
    Key = normalized effect text before the first '.', placeholder stripped; only unique keys kept."""
    out, dup = {}, set()
    for r in {id(r): r for r in m.values()}.values():
        e = (r.get("effect") or "").split(".")[0]
        e = re.sub(r"[{}]|\+|%|\bx\b", " ", e)
        k = re.sub(r"[^a-z0-9]", "", e.lower())
        if not k:
            continue
        if k in out:
            dup.add(k)
        out[k] = r
    return {k: v for k, v in out.items() if k not in dup}

def _cands(name):
    c = [name.split(":", 1)[1] if ":" in name else name]
    key = re.match(r"([A-Za-z]+[A-Z]\d+)\b", name)  # StampA28 Lv62 -> StampA28
    if key:
        c.append(key.group(1))
    # Gallery (Thread 111): runner keys tag_<ID>/trophy_<ID> already use the Toolbox ID (= save index, 0 mismatches).
    # corgan labels nametags 1-based: NametagN = tag_<N-1> (9 of 9 owned tags' levels agree on the 12-08 save; tag_N
    # put Nametag13 Lv3 on a level-1 tag). Trophies use the same number: TrophyN = trophy_N (Trophy3/7 slot0/1 = the two
    # in gallery inventory). Level in the label must equal the row level, else no join (checked in _match).
    g = re.match(r"Nametag(\d+)\b", name)
    if g:
        c.append("tag_%d" % (int(g.group(1)) - 1))
    g = re.match(r"Trophy(\d+)\b", name)
    if g:
        c.append("trophy_" + g.group(1))
    return c

# parent-path label words allowed per upgrades system (a parent only counts when its label names that system)
_LAB = {"bubbles": ("bubble",), "vials": ("vial",), "stamps": ("stamp",), "arcade": ("arcade",), "sigils": ("sigil",),
        "grimoire": ("grimoire",), "compass": ("compass",), "tesseract": ("arcane", "tesseract"), "gallery": ("nametag", "trophy", "gallery"),
        "breeding": ("breeding", "pet", "shiny"), "emperor": ("emperor",), "legend_talents": ("legend",), "atom_collider": ("atom",),
        "salt_lick": ("salt lick",), "equinox": ("equinox",), "star_signs": ("star sign", "sign"), "prayers": ("prayer",),
        "post_office": ("post office",), "summoning": ("summoning",), "zenith_market": ("zenith",), "menagerie": ("menagerie",),
        "beanstalk": ("beanstalk", "golden food"), "gaming": ("superbit", "super bit", "palette", "gaming"), "owl": ("owl",),
        "hat_rack": ("hat",), "cape_vine": ("cape",), "islands": ("shimmer", "island")}

def _lab_ok(seg, sysk):
    lab = seg.split(":", 1)[0].strip().lower()
    return any(lab.startswith(w) for w in _LAB.get(sysk, ()))

def _match(term, m, eff=None, sysk=None):
    """Leaf name first, then its notes (kazam bubble 13 -> bubble_kazam_13), then the
    deepest named parent on its path (formula pieces like Level/Base under 'Bubble: X'),
    then effect text. Returns (row, via) or (None, None). Never fuzzy."""
    t = term.get("term") or ""
    for c in _cands(t):
        r = m.get(_norm(c))
        if r:
            lv = re.search(r"\bLv(\d+)\b", t)
            if r.get("category") == "nametag" and lv and r.get("level") is not None and int(lv.group(1)) != r.get("level"):
                continue
            return r, "name"
    for n in (term.get("notes") or {}).values():
        g = re.search(r"(power|quicc|high-?iq|kazam) bubble (\d+)", str(n), re.I)
        if g:
            r = m.get(_norm("bubble_%s_%s" % (_BUB[g.group(1).lower()], g.group(2))))
            if r:
                return r, "note"
        break
    for seg in reversed([x.strip() for x in (term.get("path") or "").split(">")]):
        if ":" not in seg or not _lab_ok(seg, sysk):
            continue
        for c in _cands(seg):
            r = m.get(_norm(c))
            if r:
                return r, "parent"
    if sysk == "breeding":
        # Thread 112: corgan puts shiny pieces (Shiny Lv, Bonus/Lv, Shiny EXP) under "Breeding: <stat> > <Pet>"; the pet
        # segment has no ':' so the parent pass skips it. Pet after a Breeding: segment -> that pet's shiny_ row.
        segs = [x.strip() for x in (term.get("path") or "").split(">")]
        for i, seg in enumerate(segs[:-1]):
            if seg.lower().startswith("breeding:") and ":" not in segs[i + 1]:
                r = m.get("shiny" + _norm(segs[i + 1]))
                if r:
                    return r, "pet"
    if eff:
        for seg in [t] + list(reversed([x.strip() for x in (term.get("path") or "").split(">")])):
            if ":" in seg and _lab_ok(seg, sysk):
                r = eff.get(_norm(seg.split(":", 1)[1]))
                if r:
                    return r, "effect"
    return None, None

# Thread 112: terms that are no single upgrade row (aggregates, multipliers, progress counters). Tagged so how-to text
# covers them by system instead of reading as join gaps. Exact term or path-segment match only; reasons are my read.
NO_ROW = {
    "Summoning win bonus": "sum of summoning battle wins (each battle is a one-time win, no levels)",
    "Islands": "Shimmer multiplier from island progress, not a shop row",
    "Equinox": "account progress / cloud counters, not an Equinox upgrade level",
    "Cape vine": "cape vine multiplier or a cape not in the upgrades rows (owned maxed rows are not indexed)",
    "Gaming superbits": "superbit already bought or not in the upgrades rows (bought rows are not indexed)",
    "Owl": "owl feathers are on the ignore list (PLAN 7.6)",
}

def join(levers, upgrades):
    """Adds term['upgrade'] = {level, max_level, maxed, cost, cost_currency} where matched.
    Returns (matched, mappable) counts."""
    idx = _index(upgrades)
    effs = {k: _effect_index(v) for k, v in idx.items()}
    hit = tot = 0
    for st in (levers.get("stats") or levers).values():
        if not (isinstance(st, dict) and "terms" in st):
            continue
        for t in st["terms"]:
            m = idx.get(SYS.get(t.get("system")))
            if not m:
                continue
            tot += 1
            sk = SYS.get(t.get("system"))
            r, via = _match(t, m, effs.get(sk), sk)
            if r:
                hit += 1
                lv, mx = r.get("level"), r.get("max_level")
                t["upgrade"] = {"level": lv, "max_level": mx,
                                "maxed": bool(mx) and lv is not None and lv >= mx,
                                "cost": r.get("cost"), "cost_currency": r.get("cost_currency"),
                                "name": r.get("name"), "via": via}
            elif t.get("system") in NO_ROW:
                t["upgrade_none"] = NO_ROW[t["system"]]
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
