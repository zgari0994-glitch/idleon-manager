"""Summoning: Endless progress and tries left (T273, Claude's review)."""
import json
from pathlib import Path
from data import load
ROOT = Path(__file__).resolve().parent.parent


def build():
    D = load(); n = D.get('account.summoning.highestEndlessLevel'); goal = next((g for g in (250, 300, 350) if n < g), None)
    return {'snapshot': D.stamp, 'save_utc': None, 'endless': n, 'goal': goal, 'open': goal is not None}


if __name__ == '__main__':
    x = build(); (ROOT / 'model/summoning_review.json').write_text(json.dumps(x, indent=1)); print(x)
