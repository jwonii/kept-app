"""Estimate monthly Lucky Board prize rates for three keeper profiles."""

import math
import random
from itertools import product


# Assumption: monthly keep probabilities for the same cells A through I,
# in row-major order. Each profile models independent cell outcomes.
PROFILES = {
    "Casual": (0.46, 0.39, 0.34, 0.31, 0.42, 0.28, 0.24, 0.35, 0.30),
    "Regular": (0.69, 0.61, 0.55, 0.52, 0.64, 0.47, 0.43, 0.57, 0.50),
    "Keen": (0.86, 0.80, 0.75, 0.72, 0.82, 0.67, 0.61, 0.77, 0.70),
}

SEED = 20261219
TRIALS = 200_000
SHIFT = 0.10  # Assumption: stress-test every cell by ±10 percentage points.
LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def thresholds(kept):
    """Return whether a keeper reaches each cumulative prize threshold."""
    lines = sum(all(kept[cell] for cell in line) for line in LINES)
    return lines >= 1, lines >= 2, all(kept)


def simulate(chances, rng):
    totals = [0, 0, 0]
    for _ in range(TRIALS):
        kept = tuple(rng.random() < chance for chance in chances)
        for tier, reached in enumerate(thresholds(kept)):
            totals[tier] += reached
    return tuple(total / TRIALS for total in totals)


def exact(chances):
    """Weight all 512 possible boards by their modeled probabilities."""
    totals = [0.0, 0.0, 0.0]
    for kept in product((False, True), repeat=9):
        weight = math.prod(
            chance if filled else 1 - chance for filled, chance in zip(kept, chances)
        )
        for tier, reached in enumerate(thresholds(kept)):
            if reached:
                totals[tier] += weight
    return tuple(totals)


def print_rates(profile, scenario, rates):
    one_line, two_lines, blackout = rates
    percentages = f"{one_line:>8.3%}  {two_lines:>8.3%}  {blackout:>11.6%}"
    print(f"{profile:8}  {scenario:13}  {percentages}")


def main():
    rng = random.Random(SEED)
    print(f"{TRIALS:,} simulated keeper-months per profile, seed {SEED}")
    print(f"{'Profile':8}  {'Scenario':13}  {'1+ lines':>8}  {'2+ lines':>8}  {'Blackout':>11}")
    for profile, chances in PROFILES.items():
        print_rates(profile, "Simulation", simulate(chances, rng))
        print_rates(profile, "Exact lower", exact([max(0, p - SHIFT) for p in chances]))
        print_rates(profile, "Exact base", exact(chances))
        print_rates(profile, "Exact higher", exact([min(1, p + SHIFT) for p in chances]))


if __name__ == "__main__":
    main()
