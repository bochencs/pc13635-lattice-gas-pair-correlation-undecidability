"""Check the added bits and counts in promise.md for the three-tile example."""

from collections import Counter
from fractions import Fraction
from itertools import product

from check import allowed, origin, steps, types


def tile_law(step, second_law):
    """Compute an edge law by summing over the 3x3 sparse patterns and full stripes."""
    patterns = [{}, *({origin: i} for i in types)]
    for edge in steps:
        for i, j in product(types, repeat=2):
            if allowed(i, j, edge):
                patterns.append({origin: i, edge: j})
    w = Fraction(1, len(patterns))
    p = w / 74
    pairs = Counter()
    for pattern in patterns:
        weight = w
        if second_law:
            if len(pattern) == 2:
                edge = next(k for k in pattern if k != origin)
                tile = pattern[origin]
                if tile < 2 and pattern[edge] == (tile + edge[0]) % 2:
                    weight -= 9 * p / 2
            elif pattern and pattern[origin] < 2:
                weight += 63 * p / 2
            elif not pattern:
                weight -= 28 * p
        wrapped = {(x % 3, y % 3): tile for (x, y), tile in pattern.items()}
        for x, y in product(range(3), repeat=2):
            neighbor = ((x + step[0]) % 3, (y + step[1]) % 3)
            pairs[wrapped.get((x, y)), wrapped.get(neighbor), False] += weight / 9
    if second_law:
        for tile in (0, 1):
            pairs[tile, (tile + step[0]) % 2, True] += p / 2
    assert sum(pairs.values()) == 1
    return pairs, p


def indicators(tile, g, h, j, active, x, coin):
    v = int(tile is not None) + h
    y = 1 - x if active else x
    s = (x, x) if active else (v * coin, v * (1 - coin))
    assert x - y + v == sum(s)
    bits = [int(tile == i) for i in types for _ in range(2)]
    bits.extend((g, g, h, j, x, x, y, y, *s))
    occupied = [0, 1, 2, *(3 + 2 * n + bit for n, bit in enumerate(bits))]
    if h + j:
        occupied.append(3 + 2 * len(bits))
    return occupied


def table(step, second_law):
    pairs, p = tile_law(step, second_law)
    iid = ((0, 0), (1, 1)) if step == origin else tuple(product((0, 1), repeat=2))
    cases = Counter()
    for (i, j, active), probability in pairs.items():
        for left, right in iid:
            cases[i, j, 0, 0, 0, left, right, active] += probability / (2 * len(iid))
    if not second_law:
        cases[None, None, 1, 1, 1, 0, 0, True] += p / 2
        cases[None, None, 1, 0, 0, 0, 0, False] += p / 2
        for left in (0, 1):
            right = left if step == origin else 1 - left
            cases[None, None, 1, left, right, 0, 0, False] += p / 2
    for left, right in iid:
        cases[None, None, 1, left, right, 0, 0, False] += (
            Fraction(1) - (0 if second_law else 4 * p)
        ) / (2 * len(iid))
    assert sum(cases.values()) == 1
    result = Counter()
    for (i, j, g, h1, h2, j1, j2, active), probability in cases.items():
        for x in (0, 1):
            for a, b in iid:
                left = indicators(i, g, h1, j1, active, x, a)
                right = indicators(j, g, h2, j2, active, x, b)
                weight = probability / (2 * len(iid))
                for pair in product(left, right):
                    result[pair] += weight
    return result


if __name__ == "__main__":
    for step in (origin, (1, 0), (0, 1)):
        ordinary = table(step, False)
        assert ordinary == table(step, True)
        extra = max(i for i, j in ordinary)
        base = (extra + 3) // 2
        if step == origin:
            assert sum(v for (i, j), v in ordinary.items() if i == j) == base + Fraction(1, 2)
            assert sum(v for (i, j), v in ordinary.items() if i != j and max(i, j) < extra) == base * (base - 1)
            assert sum(v for (i, j), v in ordinary.items() if i < extra and j == extra) == Fraction(base, 2)
        else:
            assert sum(ordinary.values()) == (base + Fraction(1, 2)) ** 2
    print(f"{3 * (extra + 1)**2} rational entries match for the two promised laws")
    print("All three class count identities and the edge count identity passed")
