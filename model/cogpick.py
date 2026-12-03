"""Which corgan cog goal the card shows: follows the main goal (model/goalpick.py), recomputed every pull. My read, not sourced.
- Main goal about flags -> flaggy. About construction/cogs: leveling/exp -> conexp, else build. Anything else -> weighted (1/3 each).
- No flip-flop: the pick only moves when the main goal moves (data), and the runner keeps a plan unless a new one is >0.5% better on the same board.
"""
import re


def pick():
    try:
        import goalpick
        s = goalpick.status()
    except Exception as e:
        return 'weighted', f'main goal unavailable ({e.__class__.__name__}), so balanced'
    g = s.get('goal') or '?'
    t = f"{g} {s.get('why') or ''} {s.get('target') or ''}".lower()
    if re.search(r'\bflag', t):
        return 'flaggy', f'main goal {g} needs flags'
    if re.search(r'construct|\bcogs?\b|build rate|tower', t):
        if re.search(r'level|\bexp\b|experience', t):
            return 'conexp', f'main goal {g} is construction leveling'
        return 'build', f'main goal {g} needs build rate'
    return 'weighted', f'main goal {g} does not lean on one cog stat, so balanced'
