"""Finite checks for all_radii.md and UNDECIDABLE.md, using exact rational arithmetic."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod


def check_labels(side, radius):
    """Compare the grid label orbit to the two independent one-mark choices."""
    cases = 0
    for step in product(range(-radius, radius + 1), repeat=3):
        previous = []
        for n in range(max(6, side), max(6, side) + 4):
            grid = Counter()
            auxiliary = Counter()
            for i, j in product(range(n), repeat=2):
                key = (i == 0, j == 0, (i + step[0]) % n == 0, (j + step[1]) % n == 0)
                grid[key] += 1
            choices = {i: 1 for i in range(side)}
            choices[None] = n - side
            for i, j in product(choices, repeat=2):
                key = (i == 0, j == 0, i == step[0] % side, j == step[1] % side)
                auxiliary[key] += choices[i] * choices[j]
            for key in product((False, True), repeat=4):
                assert auxiliary[key] == grid[key]
            assert sum(auxiliary.values()) == n**2
            previous.append(grid)
            cases += 1
        # Counts are n^2 times the probabilities. Quadratic dependence on 1/n
        # means that these counts are quadratic in n.
        for key in product((False, True), repeat=4):
            a, b, c, d = [row[key] for row in previous]
            assert a - 3 * b + 3 * c - d == 0
    return cases


def check_walk(side):
    """Check every start phase, including crossings of both half-period seams."""
    sums = Counter()
    for half in product((-1, 0, 1), repeat=side):
        weight = 2**half.count(0)
        steps = half + tuple(-s for s in half)
        assert sum(steps) == 0
        for phase in range(2 * side):
            delta = 0
            for duration in range(1, side + 1):
                delta += steps[(phase + duration - 1) % (2 * side)]
                sums[phase, duration, delta] += weight
    for (phase, duration, delta), weight in sums.items():
        assert weight == 4**(side - duration) * comb(2 * duration, duration + delta)
    assert len(sums) == 2 * side * (side**2 + 2 * side)
    return len(sums)


def check_activation():
    """Verify the G=1 active component against an asymmetric Bernoulli field."""
    c = Fraction(2, 7)
    p = c**9 / 3
    joint = Counter()
    active = 0
    for field in product((0, 1), repeat=9):
        probability = prod(c if bit else 1 - c for bit in field)
        if all(field):
            active += probability * p / c**9
        for j in range(1, 9):
            joint[j] += probability * field[0] * field[j]
    assert active == p
    assert all(value == c**2 for value in joint.values())


if __name__ == "__main__":
    checks = sum(check_labels(side, radius) for side, radius in ((6, 1), (3, 1), (5, 2), (7, 3)))
    sums = sum(check_walk(side) for side in (3, 5, 7))
    check_activation()
    print(f"{checks} three-dimensional label tables and {sums} walk probabilities agree.")
    print("The 3 by 3 torus activation and all Bernoulli pair probabilities agree.")
