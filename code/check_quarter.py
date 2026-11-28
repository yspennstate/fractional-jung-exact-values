"""Numerical check of the 7k-point construction in the proof of N_{7k}(1/4) = k, for k = 2 and k = 3.

For each k: build the 6k outer points (1/2 + eps*s_i) e_i, s_i = (-1)^floor(i/k), and k inner points on a circle of radius rho.
Report the diameter minus 1, and the least minimum-enclosing-disk radius over all (k+1)-subsets minus 1/4 (must be > 0),
computed at 60 significant digits. Also reports the same for the unperturbed set (eps = 0), where it must be <= 0.
"""
import itertools
import sys
from mpmath import mp, mpf, cos, sin, pi, sqrt

mp.dps = 60


def circ(a, b, c):
    ax, ay = a; bx, by = b; cx, cy = c
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    if d == 0:
        return None
    ux = ((ax * ax + ay * ay) * (by - cy) + (bx * bx + by * by) * (cy - ay) + (cx * cx + cy * cy) * (ay - by)) / d
    uy = ((ax * ax + ay * ay) * (cx - bx) + (bx * bx + by * by) * (ax - cx) + (cx * cx + cy * cy) * (bx - ax)) / d
    return (ux, uy)


def dist(p, q):
    return sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)


def mec_radius(pts):
    best = None
    tol = mpf(10) ** (-50)
    cands = []
    for a, b in itertools.combinations(pts, 2):
        cands.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
    for a, b, c in itertools.combinations(pts, 3):
        u = circ(a, b, c)
        if u is not None:
            cands.append(u)
    for c in cands:
        r = max(dist(c, p) for p in pts)
        # c is feasible by construction (r is the max); MEC radius = min over these candidate centres
        if best is None or r < best:
            best = r
    return best


def build(k, rho, eps):
    pts = []
    for i in range(6 * k):
        t = 2 * pi * i / (6 * k)
        s = 1 if (i // k) % 2 == 0 else -1
        rad = mpf(1) / 2 + eps * s
        pts.append((rad * cos(t), rad * sin(t)))
    for j in range(k):
        t = 2 * pi * j / k
        pts.append((rho * cos(t), rho * sin(t)))
    return pts


def report(k, rho, eps):
    pts = build(k, rho, eps)
    diam = max(dist(p, q) for p, q in itertools.combinations(pts, 2))
    worst = min(mec_radius(list(S)) for S in itertools.combinations(pts, k + 1))
    print(f"k={k} rho={mp.nstr(rho, 6)} eps={mp.nstr(eps, 6)} n={len(pts)} diam-1={mp.nstr(diam - 1, 5)} "
          f"min MEC radius over (k+1)-subsets - 1/4 = {mp.nstr(worst - mpf(1) / 4, 8)}")
    return diam - 1, worst - mpf(1) / 4


tol = mpf(10) ** (-40)
ok = True
for k, rho, eps in [(2, mpf("0.004"), mpf("1e-5")), (3, mpf("0.0015"), mpf("1e-6"))]:
    d, gap = report(k, rho, eps)
    ok = ok and abs(d) <= tol and gap > tol
    d, base = report(k, rho, mpf(0))
    ok = ok and abs(d) <= tol and abs(base) <= tol
print("ALL PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
