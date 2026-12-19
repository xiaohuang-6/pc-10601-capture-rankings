"""Run with ordinary Python 3.9+ and assertions enabled. No external dependencies."""
from fractions import Fraction as F
from math import prod

if not __debug__:
    raise RuntimeError("Run without -O")


def exp_bounds(x):
    """Enclose exp(x) for x >= 0 by a positive Taylor sum and geometric tail."""
    assert 0 <= x <= 2
    term = lo = F(1)
    for j in range(1, 40):
        term *= x / j
        lo += term
    return lo, lo + term * x / 40 / (1 - x / 41)


def example(depths, k0, s):
    lam, temp = F(4, 5), F(1, 40)
    assert depths[1] - depths[0] == 2 * temp
    assert 0 < depths[0] < depths[1] < lam
    a = []
    for D in depths:
        lo, hi = exp_bounds((lam - D) ** 2 / (4 * temp * lam))
        a.append((1 / hi, 1 / lo))
    el, eh = exp_bounds(F(2))
    q1 = (1 / (1 + eh), 1 / (1 + el))
    q2 = (1 - q1[1], 1 - q1[0])
    d = F(1, 1000) + k0 * s
    nom = [d * (a[0][j] + a[1][j]) / 2 + a[0][j] * a[1][j] for j in range(2)]
    den = [d + q1[j] * a[1][j] + q2[j] * a[0][j] for j in range(2)]
    return nom[0] / den[1], nom[1] / den[0]


for speed, sign in [(F(1, 1000), 1), (F(1), -1), (F(1000), 1)]:
    x = example([F(450, 1000), F(500, 1000)], F(1), speed)
    y = example([F(446, 1000), F(496, 1000)], F(1, 1000), speed)
    assert max(x[1] - x[0], y[1] - y[0]) < F(1, 10**25)
    assert (x[0] - y[1] if sign == 1 else y[0] - x[1]) > F(1, 500)
    print("s = %s   X %.9f   Y %.9f   sign %+d" % (speed, float(x[0]), float(y[0]), sign))


def realize(nodes, poles, c):
    """Parameters in the reset construction with delta = b = k1 = 1."""
    q = [F(prod(t - h for t in poles), prod(g - h for g in nodes if g != h)) for h in nodes]
    k0 = sum(p * val / (h - 1) for p, val, h in zip(q, c, nodes))
    a = [k0 * (h - 1) for h in nodes]
    pi = [p * val / rate for p, val, rate in zip(q, c, a)]
    assert min(a + pi + q) > 0 and sum(q) == sum(pi) == 1

    def apparent(s):
        d = k0 * (s + 1)
        T = sum(p / (d + r) for p, r in zip(q, a)) / sum(
            p * r / (d + r) for p, r in zip(pi, a))
        u = [r * (d * p * T + w) / (d + r) for r, p, w in zip(a, pi, q)]
        v = [(z + s * p) / (1 + s) for z, p in zip(u, q)]
        assert sum(u) == sum(v) == 1
        assert sum(z / r for z, r in zip(u, a)) == T
        for i, r in enumerate(a):
            assert u[i] - v[i] == s * k0 * (pi[i] * T - u[i] / r)
            assert v[i] - u[i] == s * (q[i] - v[i])
        return 1 / T
    return apparent


for m in range(2, 8):
    roots = range(1, 2 * m - 1)
    nodes = [[2 + j + 4 * i for i in range(m)] for j in range(2)]
    poles = [[4 + j + 4 * i for i in range(m - 1)] for j in range(2)]
    both = poles[0] + poles[1]
    residue = {t: F(prod(-t - r for r in roots), prod(p - t for p in both if p != t)) for t in both}
    c = [[(1 - j) + (-1)**j * sum(residue[t] / (t - h) for t in poles[j])
          for h in nodes[j]] for j in range(2)]
    offset = 1 + max(map(abs, c[0] + c[1]))
    X, Y = [realize(nodes[j], poles[j], [v + offset for v in c[j]]) for j in range(2)]
    for k in range(1, 4 * m - 2):
        s = F(k, 2)
        delta = X(s) - Y(s)
        assert delta == prod(s - r for r in roots) / prod(s + t for t in both)
        assert (delta == 0) == (s in roots)
        if k % 2:
            assert delta * (-1)**(k // 2) > 0
    print("m = %d   %d crossings and interleaved signs verified" % (m, len(roots)))
