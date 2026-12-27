"""Exact finite checks for the binary Wang-tile reduction. Python standard library."""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product

origin = (0, 0)
steps = ((1, 0), (0, 1), (1, 1), (1, -1))
types = (0, 1, 2)
torus = tuple(product(range(3), repeat=2))


def allowed(i, j, step):
    if step == (1, 0):
        return (i, j) in ((0, 1), (1, 0), (2, 2))
    if step == (0, 1):
        return i == j
    return True


def positions(tile, x, coin, active):
    y = 1 - x if active else x
    if active:
        s = (x, x)
    elif tile is not None:
        s = (coin, 1 - coin)
    else:
        s = (0, 0)
    assert x - y + int(tile is not None) == sum(s)
    bits = [int(tile == i) for i in types for _ in range(2)]
    bits.extend((x, x, y, y, *s))
    return (0, 1, 2, *(3 + 2 * n + bit for n, bit in enumerate(bits)))


def moments(tiling):
    # Both alternating stripes (0,1) and constant type 2 obey the rules.
    patterns = [{}, *({origin: i} for i in types)]
    for step in steps:
        for i, j in product(types, repeat=2):
            if allowed(i, j, step):
                patterns.append({origin: i, step: j})
    volume, half_count = len(torus), len(steps)
    w = Fraction(1, len(patterns))
    p = w / (2 * (1 + volume * half_count))
    laws = []
    for pattern in patterns:
        if len(pattern) == 2:
            step = next(k for k in pattern if k != origin)
            frequency = sum(
                pattern[origin] == i and pattern[step] == tiling[(n + step[0]) % len(tiling)]
                for n, i in enumerate(tiling)
            )
            weight = w - p * volume * frequency / len(tiling)
        elif pattern:
            frequency = tiling.count(pattern[origin])
            weight = w + p * volume * (2 * half_count - 1) * frequency / len(tiling)
        else:
            weight = w - p * (1 + (half_count - 1) * volume)
        assert weight >= 0
        wrapped = {(x % 3, y % 3): tile for (x, y), tile in pattern.items()}
        laws.append((wrapped, weight))
    assert sum(weight for _, weight in laws) == 1 - p
    moments_by_step = {}
    for step in (origin, *steps):
        pairs = Counter()
        for pattern, weight in laws:
            for x, y in torus:
                site = (x, y)
                neighbor = ((x + step[0]) % 3, (y + step[1]) % 3)
                pairs[pattern.get(site), pattern.get(neighbor), False] += weight / volume
        for n, tile in enumerate(tiling):
            pairs[tile, tiling[(n + step[0]) % len(tiling)], True] += p / len(tiling)
        table = Counter()
        for (first, second, active), weight in pairs.items():
            for x, coin, other in product((0, 1), repeat=3):
                left = positions(first, x, coin, active)
                right = positions(second, x, coin if step == origin else other, active)
                for pair in product(left, right):
                    table[pair] += weight / 8
        count = len(left)
        assert sum(table.values()) == count**2
        if step == origin:
            assert sum(value for (i, j), value in table.items() if i == j) == count
        else:
            for i, j in product(types, repeat=2):
                # Primary versus duplicate role, both in value-one position.
                assert (table[4 + 4 * i, 6 + 4 * j] > 0) == allowed(i, j, step), (i, j, step)
        moments_by_step[step] = table
    return moments_by_step, 2 * count - 3


def check_geometry(offsets, table):
    triples = tuple(combinations_with_replacement(offsets, 3))
    assert len({a + b + c for a, b, c in triples}) == len(triples)
    differences = {a - b for a, b in product(offsets, repeat=2)}
    assert min(abs(x) for x in differences if x) >= 20
    anchors = offsets[:3]
    # Try every distinct displacement and both relative orientations.
    matches = []
    for center_shift, sign in product(differences, (1, -1)):
        if all(center_shift + sign * b - a in differences for a, b in product(anchors, repeat=2)):
            matches.append((center_shift, sign))
    assert matches == [(0, 1)]
    # Recover the horizontal edge table after averaging over the walk step.
    entries = Counter()
    for (i, j), value in table.items():
        delta = offsets[j] - offsets[i]
        for x, y in product((-1, 0, 1), repeat=2):
            entries[delta + x, y] += value * (2 - abs(x)) * (2 - abs(y)) / 16
    assert sum(entries.values()) == sum(table.values())
    for i, j in product(range(len(offsets)), repeat=2):
        if i == j:
            continue
        delta = offsets[j] - offsets[i]
        assert sum(entries[delta + x, y] for x, y in product((-1, 0, 1), repeat=2)) == table[i, j]


if __name__ == "__main__":
    stripes, count = moments((0, 1))
    constant, _ = moments((2,))
    assert stripes == constant
    check_geometry([20 * (4**i - 1) for i in range(count)], stripes[1, 0])
    bases = 3 * count + 1, 3 * count**2 + 1
    check_geometry([20 * (i + bases[0] * (i**2 + bases[1] * i**3)) for i in range(count)], stripes[1, 0])
    print(f"{len(stripes) * count**2} exact pair entries agree for disjoint tilings")
    print("Both offset choices recover the orientation and horizontal exclusions")
