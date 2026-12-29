"""Exact Bernstein verification of the signed mean-curvature bounds.

Usage: python verify_mean.py data/mean-71-20.json or python verify_mean.py data/trace-96-25.json.
"""
import json
import sys
from fractions import Fraction as Q
from itertools import product
from pathlib import Path


from bernstein import Polynomial, chebyshev, bernstein, prove_positive


def verify(data, margin):
    radius = Q(data['R'])
    limit = (radius - 1) ** 2
    x = Polynomial({(1, 0): 1})
    z = Polynomial({(0, 1): 1})
    s, t = (radius - 1)*(2*x-1)-1, (z + 1) * (limit / 2)
    xs = chebyshev(2*x-1, data['ds']); zs = chebyshev(z, data['dt'])
    coeffs = iter(data['numerators'])
    fields = []
    for _ in range(3):
        f = Polynomial.of(0)
        for x_term in xs:
            for z_term in zs:
                f += Q(next(coeffs), data['denominator']) * x_term * z_term
        fields.append(f)
    assert next(coeffs, None) is None
    a, b, d = fields
    # After replacing the second variable, z on the right denotes y in [0,1].
    substitute = (2 / limit) * z * (limit - (s + 1) * (s + 1)) - 1
    zz=[]
    for k, (j, ell) in product((-1, 1), ((-1, -1), (-1, 1), (1, 1))):
        sig1 = k + j + ell
        sig2 = k*j + k*ell + j*ell
        sig3 = k*j*ell
        u = a + (j+ell)*b + j*ell*d
        us = (1/(2*(radius-1))) * u.derivative(0)
        ut = (2/limit) * u.derivative(1)
        expr = (2*sig2 + (3+s*sig1)*a + (2*sig1+2*s*sig2)*b + (sig2+3*s*sig3)*d
                + t*(-k*us + 2*(1+k*s)*ut - Q(1, 8)*u*u))
        zz.append(expr.replace_second(substitute))
    minimum_trace = Q(data['minimum_trace'])
    offsets = [Q(v) - minimum_trace for v in (-3, -1, 1, -1, 1, 3)]
    above = [idx for idx, gap in enumerate(offsets) if gap > 0]
    below = [idx for idx, gap in enumerate(offsets) if gap < 0]
    assert len(above) == len(below) == 3
    tests = [(str(idx), zz[idx]) for idx in above]
    for a, b in product(below, above):
        mixture = (offsets[b]*zz[a] - offsets[a]*zz[b]) * (1/(offsets[b]-offsets[a]))
        tests.append((f'{a},{b}', mixture))
    counts = []
    for name, expr in tests:
        leaves, depth = prove_positive(bernstein(expr - margin))
        counts.append(leaves)
        print(f'{name:>3}  boxes={leaves}  depth={depth}  lower>{margin}')
    print(f'R={radius}, minimum trace={minimum_trace}, total boxes={sum(counts)}')

    return counts


if __name__ == '__main__':
    path = Path(sys.argv[1])
    verify(json.loads(path.read_text()), Q(sys.argv[2]) if len(sys.argv)>2 else Q(1,1000))
