"""Exact bivariate rational polynomials and dyadic Bernstein subdivision."""
from fractions import Fraction as Q
from math import comb, lcm


class Polynomial:
    """Bivariate power polynomial, stored sparsely as rational coefficients."""
    def __init__(self, terms):
        self.terms = {key: Q(value) for key, value in terms.items() if value}

    @staticmethod
    def of(value):
        if isinstance(value, Polynomial):
            return value
        return Polynomial({(0, 0): value})

    def __add__(self, other):
        terms = self.terms.copy()
        for key, val in self.of(other).terms.items():
            terms[key] = terms.get(key, 0) + val
        return Polynomial(terms)

    __radd__ = __add__

    def __neg__(self):
        return Polynomial({key: -val for key, val in self.terms.items()})

    def __sub__(self, other):
        return self + (-self.of(other))

    def __rsub__(self, other):
        return self.of(other) - self

    def __mul__(self, other):
        other = self.of(other)
        terms = {}
        for (i, j), a in self.terms.items():
            for (k, ell), b in other.terms.items():
                key = i + k, j + ell
                terms[key] = terms.get(key, 0) + a * b
        return Polynomial(terms)

    __rmul__ = __mul__

    def derivative(self, axis):
        terms = {}
        for (i, j), val in self.terms.items():
            if axis == 0 and i:
                terms[i - 1, j] = i * val
            if axis == 1 and j:
                terms[i, j - 1] = j * val
        return Polynomial(terms)

    def replace_second(self, value):
        """Horner substitution for the second variable only."""
        d = max(j for _, j in self.terms)
        ans = self.of(0)
        for power in range(d, -1, -1):
            group = Polynomial({(i, 0): c for (i, j), c in self.terms.items() if j == power})
            ans = ans * value + group
        return ans


def chebyshev(var, degree):
    terms = [Polynomial.of(1)]
    if degree:
        terms.append(var)
    for _ in range(2, degree + 1):
        terms.append(2 * var * terms[-1] - terms[-2])
    return terms


def bernstein(poly):
    """Convert powers to tensor Bernstein coefficients, with one positive denominator."""
    n = max(i for i, _ in poly.terms)
    m = max(j for _, j in poly.terms)
    tmp = [[Q(0) for _ in range(m + 1)] for _ in range(n + 1)]
    for (i, j), c in poly.terms.items():
        for p in range(i, n + 1):
            tmp[p][j] += c * Q(comb(p, i), comb(n, i))
    coeffs = [[sum(tmp[p][j] * Q(comb(q, j), comb(m, j)) for j in range(q + 1))
               for q in range(m + 1)] for p in range(n + 1)]
    den = lcm(*(v.denominator for row in coeffs for v in row))
    return [[int(v * den) for v in row] for row in coeffs]


def split_rows(coeffs):
    """Halve each row by de Casteljau, clearing the common factor 2^degree."""
    left, right = [], []
    for row in coeffs:
        vals = row
        n = len(vals) - 1
        lo, hi = [], []
        for step in range(n + 1):
            lo.append(vals[0] << (n - step))
            hi.append(vals[-1] << (n - step))
            vals = [a + b for a, b in zip(vals, vals[1:])]
        left.append(lo)
        right.append(list(reversed(hi)))
    return left, right


def prove_positive(coeffs, depth=0):
    if min(min(row) for row in coeffs) > 0:
        return 1, depth
    if min(coeffs[0][0], coeffs[0][-1], coeffs[-1][0], coeffs[-1][-1]) <= 0:
        raise AssertionError('Nonpositive corner of a subdivision rectangle')
    if depth == 30:
        raise AssertionError('Subdivision limit')
    if depth % 2 == 0:
        left, right = (list(zip(*piece)) for piece in split_rows(list(zip(*coeffs))))
    else:
        left, right = split_rows(coeffs)
    n1, d1 = prove_positive(left, depth + 1)
    n2, d2 = prove_positive(right, depth + 1)
    return n1 + n2, max(d1, d2)
