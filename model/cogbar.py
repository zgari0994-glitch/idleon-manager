"""Cog card guard (Zack, Thread 7): no goal pick. One worth-it bar for every corgan goal.
Under the bar that goal says 'fine, no changes' and shows no moves. Raise to 10 if rearranges come too often."""
WORTH_IT_PCT = 5


def gain(g, r):
    """Weighted = corgan's weighted score gain; single goal = that stat's change."""
    return round((r['score'] - 1) * 100, 2) if g == 'weighted' else r['change_pct'].get(g, 0)
