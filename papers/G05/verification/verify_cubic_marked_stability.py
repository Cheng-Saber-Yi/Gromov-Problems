"""Rational two-site switch on disjoint Voronoi face tubes around special markings."""
from fractions import Fraction as F
from itertools import product

from verify_cubic_marked_moment import (MAXIMIZERS_IN_EIGHTHS, SHARP_CORNERS_IN_EIGHTHS,
                                       STABILITY, TARGET, dirichlet_cell, moments)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sites_at_mark(mark):
    x, y, z = (F(n, 8) for n in mark)
    half = F(1, 2)
    actions = [((1, 1, 1), (0, 0, 0)), ((1, -1, -1), (half, -2*y, -2*z)),
               ((-1, 1, -1), (-2*x, half, half-2*z)),
               ((-1, -1, 1), (half-2*x, half-2*y, half))]
    sites = {}
    for signs, offset in actions:
        for shift in product(range(-3, 4), repeat=3):
            e = tuple(a+b for a, b in zip(offset, shift))
            # At each certified prism point both sites have distance <1,
            # and the coordinate norm of that point is <1. Hence only |e| <2
            # can compete. The translations just enumerated exhaust that ball.
            if 0 < dot(e, e) < 4:
                sites[e] = signs
    return sites


def local_bound(mark, power=18, trim=F(1, 256)):
    radius = F(1, 2**power)
    sites = sites_at_mark(mark)
    matrix = [[F(0) for _ in range(3)] for _ in range(3)]
    faces = dirichlet_cell(mark, 8)
    for face in faces:
        points = [tuple(F(x, p[3]) for x in p[:3]) for p in face]
        candidates = [d for d in sites if all(2*dot(p, d) == dot(d, d) for p in points)]
        if len(candidates) != 1:
            raise ArithmeticError("Missing or ambiguous facet")
        d, = candidates
        signs = sites[d]
        k = max(range(3), key=lambda i: abs(d[i]))
        i, j = (k+1) % 3, (k+2) % 3
        center = tuple(sum(p[i] for p in points)/len(points) for i in range(3))
        patch = [tuple((1-trim)*p[i]+trim*center[i] for i in range(3)) for p in points]
        vectors = [tuple((1-s)*x+s*t for s, x, t in zip(signs, p, d)) for p in patch]
        numerator = max(sum(abs(x) for x in v) for v in vectors) * radius
        tube_width = numerator/(abs(d[k])-(1-signs[k])*radius)
        for p in patch:
            for sign in (-1, 1):
                v = tuple(x + (sign*tube_width if idx == k else 0) for idx, x in enumerate(p))
                dist_first = dot(v, v)
                vd = tuple(x-y for x, y in zip(v, d))
                dist_second = dot(vd, vd)
                if max(dist_first, dist_second) >= 1:
                    raise ArithmeticError("Prism exceeds the certified neighbor list")
                # The two differences of squared distances are affine on the prism.
                for e in sites:
                    if e != d and dot(e, e)-2*dot(v,e) <= max(0, dist_second-dist_first):
                        raise ArithmeticError(f"Prism meets a third site at mark {mark}")
        for n in range(1, len(patch)-1):
            a, b, c = patch[0], patch[n], patch[n+1]
            area = abs((b[i]-a[i])*(c[j]-a[j])-(b[j]-a[j])*(c[i]-a[i]))/2
            vs = [vectors[t] for t in (0, n, n+1)]
            totals = tuple(sum(t) for t in zip(*vs))
            weight = 2*area/(12*(abs(d[k])+(1-signs[k])*radius))
            for u, w in product(range(3), repeat=2):
                matrix[u][w] += weight*(totals[u]*totals[w] + sum(v[u]*v[w] for v in vs))
    value, centroid = moments(mark, 8)
    if any(centroid):
        raise ArithmeticError("Frozen center is not stationary")
    # Switching gain >= h^T matrix h; the cost of freezing is |h|^2.
    margins = [matrix[i][i]-1-sum(abs(matrix[i][j]) for j in range(3) if j != i)
               for i in range(3)]
    if mark in SHARP_CORNERS_IN_EIGHTHS:
        nearest, = [s for s in MAXIMIZERS_IN_EIGHTHS if sum((x-y)**2 for x,y in zip(s,mark)) == 1]
        assert TARGET-value == STABILITY/64
        weak, = [i for i in range(3) if nearest[i] != mark[i]]
        # Nearest special mark points inward in this coordinate. Its distance
        # squared falls by |h_weak|/4, in addition to the common |h|^2 term.
        margins[weak] += STABILITY/(4*radius)
    else:
        assert value == TARGET
    if min(margins) <= STABILITY:
        raise ArithmeticError(f"Insufficient quadratic margin {margins}")
    return min(margins)


if __name__ == "__main__":
    for p in MAXIMIZERS_IN_EIGHTHS + SHARP_CORNERS_IN_EIGHTHS:
        margin = local_bound(p)
        print(p, margin, float(margin))
