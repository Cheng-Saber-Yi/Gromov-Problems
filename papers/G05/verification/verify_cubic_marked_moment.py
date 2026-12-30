"""Exact Dirichlet-cell moments and box upper bounds for the unit cubic HW quotient."""

from fractions import Fraction
from functools import cmp_to_key
from itertools import product
from math import gcd, lcm


def initial_cube():
    faces = []
    for axis, sign in product(range(3), (-1, 1)):
        face = []
        for u, v in ((-1, -1), (-1, 1), (1, 1), (1, -1)):
            vertex = [0, 0, 0, 2]
            vertex[axis] = sign
            vertex[(axis + 1) % 3] = u
            vertex[(axis + 2) % 3] = v
            face.append(tuple(vertex))
        faces.append(face)
    return faces


def face_hull(points, normal):
    # Exact planar projection on a coordinate plane transverse to the normal.
    k = max(range(3), key=lambda i: abs(normal[i]))
    i, j = (k + 1) % 3, (k + 2) % 3

    def compare(a, b):
        return (a[i] * b[3] - b[i] * a[3]) or (a[j] * b[3] - b[j] * a[3])

    def half(sequence):
        hull = []
        for c in sequence:
            while len(hull) >= 2:
                a, b = hull[-2:]
                cross = ((b[i]*a[3] - a[i]*b[3]) * (c[j]*a[3] - a[j]*c[3])
                         - (b[j]*a[3] - a[j]*b[3]) * (c[i]*a[3] - a[i]*c[3]))
                if cross > 0:
                    break
                hull.pop()
            hull.append(c)
        return hull[:-1]

    ordered = sorted(points, key=cmp_to_key(compare))
    return half(ordered) + half(reversed(ordered))


def clip(faces, plane):
    a, b, c, d = plane
    vertices = set(v for face in faces for v in face)
    values = {v: a*v[0] + b*v[1] + c*v[2] - d*v[3] for v in vertices}
    if max(values.values()) <= 0:
        return faces
    result, cuts = [], {v for v, s in values.items() if s == 0}
    crossings = {}
    for face in faces:
        polygon = []
        old = face[-1]
        for new in face:
            s, t = values[old], values[new]
            if s*t < 0:
                edge = tuple(sorted((old, new)))
                if edge not in crossings:
                    p = tuple(abs(t)*x + abs(s)*y for x, y in zip(old, new))
                    scale = gcd(*p)
                    crossings[edge] = tuple(n // scale for n in p)
                point = crossings[edge]
                polygon.append(point)
                cuts.add(point)
            if t <= 0:
                polygon.append(new)
            old = new
        if len(polygon) >= 3:
            result.append(polygon)
    cap = face_hull(cuts, plane)
    if len(cap) < 3:
        raise ArithmeticError("Cut through a full-dimensional cell has no cap")
    return result + [cap]


def bisectors(label, denominator, weights=(1, 1, 1)):
    # All distances are in translation-length-one coordinates.
    # Homogeneous half-space: 2*D*v dot x <= v dot v for displacement v/D.
    x, y, z = label
    d = denominator
    if d % 2:
        raise ValueError("Use an even common denominator for half translations")
    s = d // 2
    offsets = [(s, -2*y, -2*z), (-2*x, s, s-2*z), (s-2*x, s-2*y, s)]
    planes = []
    for offset in offsets:
        residue = tuple((v+s) % d - s for v in offset)
        for shift in product((-d, 0, d), repeat=3):
            v = tuple(x+t for x, t in zip(residue, shift))
            weighted = tuple(w*x for w, x in zip(weights, v))
            norm = sum(x*y for x, y in zip(v, weighted))
            if norm < d*sum(abs(x) for x in weighted):
                planes.append((*[2*d*x for x in weighted], norm))
    return sorted(planes, key=lambda p: p[3])


def dirichlet_cell(label, denominator, weights=(1, 1, 1)):
    faces = initial_cube()
    for plane in bisectors(label, denominator, weights):
        faces = clip(faces, plane)
    return faces


def coordinate_moments(label, denominator, weights=(1, 1, 1)):
    if min(weights) <= 0:
        raise ValueError("Positive metric weights required for a three-dimensional cell")
    faces = dirichlet_cell(label, denominator, weights)
    volume = Fraction(0)
    second = [Fraction(0) for _ in range(3)]
    first = [Fraction(0) for _ in range(3)]
    for face in faces:
        for u, v, w in zip([face[0]]*(len(face)-2), face[1:-1], face[2:]):
            scale = lcm(u[3], v[3], w[3])
            a, b, c = [tuple(n*(scale//p[3]) for n in p[:3]) for p in (u, v, w)]
            det = abs(a[0]*(b[1]*c[2]-b[2]*c[1]) + a[1]*(b[2]*c[0]-b[0]*c[2])
                      + a[2]*(b[0]*c[1]-b[1]*c[0]))
            tetra_volume = Fraction(det, 6*scale**3)
            sums = [sum(t) for t in zip(a, b, c)]
            volume += tetra_volume
            for i in range(3):
                first[i] += tetra_volume * Fraction(sums[i], 4*scale)
                numerator = sum(vector[i]**2 for vector in (a, b, c, sums))
                second[i] += tetra_volume * Fraction(numerator, 20*scale**2)
    if volume != Fraction(1, 4):
        raise ArithmeticError(f"Incorrect cell volume {volume}")
    return tuple(4*v for v in second), tuple(4*v for v in first)


def moments(label, denominator):
    second, first = coordinate_moments(label, denominator)
    return sum(second), first


def upper_bound(moment, centroid, half_width):
    # Freeze the nearest sheet at the center of the box.
    return moment + 2*half_width*sum(abs(c) for c in centroid) + 3*half_width**2


MAXIMIZERS_IN_EIGHTHS = ((0, 0, 1), (2, 1, 0), (1, 2, 2))
SHARP_CORNERS_IN_EIGHTHS = tuple(p for p in product((0, 2), repeat=3)
                                 if min(sum((x-y)**2 for x, y in zip(p, s))
                                        for s in MAXIMIZERS_IN_EIGHTHS) == 1)
TARGET = Fraction(641, 6144)
STABILITY = Fraction(1, 96)


def certify_complement(radius_power, stability=False):
    """Prove strict inequality outside closed cubes of radius 2**(-radius_power)."""
    queue = [((1, 1, 1), 8)]
    sites = MAXIMIZERS_IN_EIGHTHS + (SHARP_CORNERS_IN_EIGHTHS if stability else ())
    visited = excluded = local = 0
    max_denominator = 8
    while queue:
        p, den = queue.pop()
        visited += 1
        max_denominator = max(max_denominator, den)
        local_radius = den >> radius_power
        if local_radius and any(max(abs(x - m*(den//8)) for x, m in zip(p, site))+1
                                <= local_radius for site in sites):
            local += 1
            continue
        value, centroid = moments(p, den)
        if value > TARGET:
            raise ArithmeticError(f"Better marking found at {p}/{den}")
        h = Fraction(1, den)
        bound = upper_bound(value, centroid, h)
        if stability:
            def distance_upper(site):
                diff = tuple(Fraction(x, den)-Fraction(y, 8) for x, y in zip(p, site))
                linear = sum(abs(STABILITY*x-c) for x, c in zip(diff, centroid))
                return value + STABILITY*sum(x*x for x in diff) + 2*h*linear + 3*(1+STABILITY)*h*h

            bound = min(distance_upper(s) for s in MAXIMIZERS_IN_EIGHTHS)
        if bound < TARGET:
            excluded += 1
            continue
        if den > 2**(radius_power + 15):
            raise ArithmeticError(f"Unresolved outside the local boxes at {p}/{den}")
        for signs in product((-1, 1), repeat=3):
            queue.append((tuple(2*x+s for x, s in zip(p, signs)), 2*den))
    return dict(visited=visited, excluded=excluded, local=local, max_denominator=max_denominator)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--complement", type=int)
    parser.add_argument("--stability", action="store_true")
    args = parser.parse_args()
    assert moments((0, 0, 0), 8)[0] == Fraction(5, 48)
    assert moments((0, 0, 1), 8)[0] == Fraction(641, 6144)
    if args.complement is not None:
        print(certify_complement(args.complement, args.stability))
    else:
        for point in MAXIMIZERS_IN_EIGHTHS:
            m, centroid = moments(point, 8)
            print(point, m, centroid)
