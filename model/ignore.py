"""Never-suggest list (brain/ignore.yaml, Zack 2026-11-29). hit(text) -> entry id or None."""
import re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
RULES = [(e['id'], re.compile(e['match'], re.I)) for e in (yaml.safe_load((ROOT / 'brain' / 'ignore.yaml').read_text()) or [])]
PATTERNS = [r.pattern for _, r in RULES]


def hit(text):
    t = str(text or '')
    return next((i for i, r in RULES if r.search(t)), None)
