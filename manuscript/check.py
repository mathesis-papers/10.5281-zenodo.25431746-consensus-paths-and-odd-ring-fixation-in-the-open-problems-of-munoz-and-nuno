"""Finite support and distance checks. Run with python3 check.py."""
from collections import deque
from fractions import Fraction
from itertools import product


def odd_intervals(n, p):
    m, q = n // 2, 1 - p
    weights = [p**(2*min(i, n-1-i)) * q**(2*(m-min(i, n-1-i))) for i in range(n)]
    h = [sum(weights[:k]) / sum(weights) for k in range(n+1)]
    assert h[1] == q**(2*m)/(2*sum(q**(2*(m-i))*p**(2*i) for i in range(m+1))-p**(2*m))
    for k in range(1, n):
        ones = {2*j % n for j in range(k)}
        fixed, ties = set(), []
        for i in range(n):
            a, b = (i-1) % n in ones, (i+1) % n in ones
            if a != b:
                ties.append(i)
            elif a:
                fixed.add(i)
        assert len(ties) == 2
        mass = [Fraction(0) for _ in range(n+1)]
        for moves in product((0, 1), repeat=2):
            y, prob = fixed.copy(), Fraction(1)
            for i, bit in zip(ties, moves):
                prob *= p if bit == (i in ones) else q
                if bit:
                    y.add(i)
            assert sum((i+2) % n not in y for i in y) == int(0 < len(y) < n)
            mass[len(y)] += prob
        a = q if k <= m else p
        assert mass[k-1:k+2] == [(1-a)**2, 2*p*q, a**2]
        assert sum(mass) == 1 and sum(v*w for v, w in zip(mass, h)) == h[k]


def distances(n, p):
    mask = (1 << n) - 1
    pred = [[] for _ in range(mask + 1)]
    stuck = set()
    for x in range(mask + 1):
        left = ((x << 1) & mask) | (x >> (n - 1))
        right = (x >> 1) | ((x & 1) << (n - 1))
        ties = left ^ right
        free = mask ^ ties
        if not free:
            stuck.add(x)
        fixed = (x if p else mask ^ x) & ties
        choice = free
        while True:
            pred[fixed | choice].append(x)
            if not choice:
                break
            choice = (choice - 1) & free
    rotations = {sum(1 << i for i in range(n) if (i + j) % 4 >= 2)
                 for j in range(4)} if n % 4 == 0 else set()
    assert stuck == rotations
    d = {0: 0, mask: 0}
    q = deque(d)
    while q:
        y = q.popleft()
        assert 0 in pred[y] and mask in pred[y]
        for x in pred[y]:
            if x not in d:
                d[x] = d[y] + 1
                q.append(x)
    for y in stuck:
        assert 0 in pred[y] and mask in pred[y]
        assert set(pred[y]) & stuck == {y if p else mask ^ y}
    assert set(range(mask + 1)) - d.keys() == stuck
    assert max(d.values()) <= 4 * n - 11
    if n % 4 == 1:
        x = sum(((i // 2) % 2) << i for i in range(n))
        assert d[x] >= (n - 1) // 2
    return d


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    print("L   configurations   all-tie states   maximum finite distance to consensus")
    for length in range(3, 15):
        d1 = distances(length, 1)
        assert d1 == distances(length, 0)
        size = 1 << length
        print(f"{length:2} {size:10} {size - len(d1):16} {max(d1.values()):17}")
    for n in range(3, 32, 2):
        for p in (Fraction(1, 5), Fraction(1, 2), Fraction(7, 10)):
            odd_intervals(n, p)
    print("Odd lengths 3 through 31, p = 1/5, 1/2, 7/10 at r = 1")
    print("All 720 interval cases satisfy the width law and harmonic equations.")
