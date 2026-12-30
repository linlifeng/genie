"""S000 baseline: buy and hold SPY. 100% every day."""

NAME = "buy and hold"


def exposures(rows):
    return [1.0] * len(rows)
