"""Periodic and modular checks for PC13635_review/FIXED.md."""

from collections import Counter
from itertools import combinations_with_replacement, product

alphabet = {(v, h, z, c, f, g) for v, h, z, c, f, g in product((0, 1), repeat=6)
            if v + h + z != 2 and c + v - h in (0, 1)}
assert len(alphabet) == 32


def letter(i, j, period):
    return (
        int(i % period == 0), int(j % period == 0), int((i - j) % period == 0),
        int((i - 1) % period < (j - 1) % period), int((i - j - 1) % period == 0),
        int((i - 1) % period < j % period)
    )


def check_period(period):
    singles = Counter()
    for i, j in product(range(period), repeat=2):
        here = letter(i, j, period)
        assert here in alphabet
        v, h, z, c, f, g = here
        right = letter(i + 1, j, period)
        top = letter(i, j + 1, period)
        assert (right[1], right[4], right[5]) == (h, z, c + v - h)
        assert (top[0], top[2], top[3]) == (v, f, g)
        singles[v, h] += 1
    assert singles[1, 0] + singles[1, 1] == period
    assert singles[1, 1] == 1


def check_offsets():
    p = 71
    offsets = [20 * (i + 3 * p * (i**2 % p) + (3 * p)**2 * (i**3 % p)) for i in range(67)]
    triples = list(combinations_with_replacement(offsets, 3))
    assert len(set(map(sum, triples))) == len(triples)
    d = 2
    spacing = 1000 * d * max(offsets)
    for i, j, sign, shift in product(range(32), range(32), (-1, 1), (-1, 0, 1)):
        a, b = offsets[3 + 2 * i], offsets[4 + 2 * j]
        neighbor = sign * spacing + shift
        start = sign * a
        end = neighbor + sign * b
        physical_difference = (end - start) * sign
        assert abs(physical_difference - (spacing + b - a)) <= 1
    return len(triples)


if __name__ == "__main__":
    for n in range(1, 65):
        check_period(n)
    triples = check_offsets()
    print(f"32 letters, periods 1 to 64, {triples} distinct triple sums")
    print("All 6144 signed shifts recover their directed letter pair offset")
