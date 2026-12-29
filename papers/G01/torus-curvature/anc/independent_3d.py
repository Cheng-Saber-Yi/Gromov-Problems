"""Independent verification of the three-dimensional signed radial certificate.

Requires SymPy. Polynomial construction, basis changes and subdivision are
independent of verify.py and bernstein.py. The default input is data/n3.json.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
from math import comb, factorial, lcm
from pathlib import Path

from sympy import QQ
from sympy.polys.rings import ring


def chebyshev(p, degree, one):
    sequence = [one, p]
    for _ in range(2, degree + 1):
        sequence.append(2*p*sequence[-1] - sequence[-2])
    return sequence[:degree+1]


def from_bernstein(coefficients, u, one):
    d = len(coefficients)-1
    return sum((a*comb(d, k)*u**k*(one-u)**(d-k)
                for k, a in enumerate(coefficients)), one*0)


def moments(values, order):
    if order == 0:
        return 1
    if order == 1:
        return sum(values)
    if order == 2:
        return sum(a*b for a, b in combinations(values, 2))
    raise ValueError(order)


def axis_tests(data):
    if data.get('basis') != 'half' or 'controls' not in data:
        raise ValueError('This verification uses a three-dimensional graph-weight certificate.')
    P, x, z = ring('x,z', QQ)
    scale = Fraction(data['R'])
    radius = QQ(scale.numerator, scale.denominator)
    limit = (radius-1)**2
    s = radius*x
    t = limit*(z+1)/2
    q = (s*s+t)/radius**2
    controls = [QQ(b, 10**8) for b in data['controls']]
    if 1 + min(0, min(controls))*limit <= 0:
        raise ValueError('No uniform lower bound on the metric determinant')
    B = from_bernstein(controls, q, P.one)
    Bh = 2/radius**2*from_bernstein(
        [(len(controls)-1)*(v-u) for u, v in zip(controls, controls[1:])], q, P.one)
    D = 1+B*t
    left = chebyshev(2*x-1, data['ds']-1, P.one)
    right = chebyshev(z, data['dt'], P.one)
    even = [P.one] + [x**2*v for v in left[:-1]]
    odd = [x*v for v in left]
    c = iter(data['numerators'])
    fields = [sum((QQ(next(c), data['denominator'])*a*b
                   for a in basis for b in right), P.zero) for basis in (even, odd, even)]
    if next(c, None) is not None:
        raise ValueError('Unconsumed coefficients')

    substitution = 2*z*(limit-(s-1)**2)/limit-1
    for radial_sign in (-1, 1):
        for outside in ((-1,-1), (-1,1), (1,1)):
            spectrum = (radial_sign, *outside)
            A = [1+s*k for k in spectrum]
            U = []
            for i in range(3):
                remaining = spectrum[:i] + spectrum[i+1:]
                U.append(sum(f*moments(remaining,j) for j,f in enumerate(fields)))
            # For an axis direction the metric has diagonal entries (D,1,1).
            # Sum the three Gauss determinants using the two fundamental forms.
            scalar = P.zero
            for i, j in combinations(range(3), 2):
                if i == 0:
                    scalar += 2*(D*spectrum[i]*spectrum[j] + (B*A[i]+Bh*t/2)*A[j])
                else:
                    scalar += 2*(D**2*spectrum[i]*spectrum[j]+D*B*A[i]*A[j])

            U0 = U[0]
            # Newton coefficient derivatives are taken BEFORE the lens substitution.
            div_W = sum(a*u for a,u in zip(A,U)) + t*(
                -radial_sign*U0.diff(x)/radius + 4*A[0]*U0.diff(z)/limit)
            div_Y = D*div_W - t*(Bh*t/2+B*A[0])*U0
            norm = D*t*U0**2
            base = scalar+div_Y-norm/8-D*QQ(1,100000)
            yield spectrum, 'axis', base.compose(z, substitution)
            if min(controls)<0 and -radial_sign in outside:
                j = spectrum.index(-radial_sign)
                penalty = B*t**2*(U0-U[j])**2/32
                yield spectrum, 'mixed', (base+penalty).compose(z, substitution)


def net(polynomial):
    """Convert powers to Bernstein using integer binomial matrices in two passes."""
    dx, dy = polynomial.degrees()
    denominator = lcm(*(v.denominator for v in polynomial.values()))
    a = [[0]*(dy+1) for _ in range(dx+1)]
    for (i,j), c in polynomial.items():
        a[i][j] = c.numerator*(denominator//c.denominator)
    def change(lines, degree):
        common = factorial(degree)
        weights = [common//comb(degree,i) for i in range(degree+1)]
        return [[sum(comb(p,i)*line[i]*weights[i] for i in range(p+1))
                 for p in range(degree+1)] for line in lines]
    return change(zip(*change(zip(*a), dx)), dy)


@lru_cache(maxsize=None)
def triangle(degree):
    """Midpoint restriction. Each row has the same positive implicit denominator."""
    return [[comb(p,j) << (degree-p) for j in range(p+1)] for p in range(degree+1)]


def split(lines):
    degree = len(lines[0])-1
    mat = triangle(degree)
    def left(line):
        return [sum(v*w for v,w in zip(line,weights)) for weights in mat]
    return [left(row) for row in lines], [left(row[::-1])[::-1] for row in lines]


def certify(grid):
    # Stack entries alternate coordinate storage so the next split is row-wise.
    pending = [(list(zip(*grid)), 0)]
    leaves = 0
    while pending:
        current, depth = pending.pop()
        if all(min(row)>0 for row in current):
            leaves += 1
            continue
        if min(current[0][0],current[0][-1],current[-1][0],current[-1][-1])<=0:
            raise ValueError('Nonpositive corner value')
        if depth>=30:
            raise ValueError('Reached the subdivision depth limit')
        for part in split(current):
            pending.append((list(zip(*part)), depth+1))
    return leaves


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path,
                        default=Path(__file__).resolve().parent/'data'/'n3.json')
    args = parser.parse_args()
    data = json.loads(args.file.read_text(encoding='utf-8'))
    counts = []
    for signs, name, poly in axis_tests(data):
        count = certify(net(poly))
        counts.append(count)
        print(f'{signs} {name}: {count}', flush=True)
    print(f'R={data["R"]}, margin=1/100000, total={sum(counts)}', flush=True)
    if Fraction(data['R']) == Fraction(167,50) and counts != [96,83,49,105,68,183,126,58,45,18]:
        raise ValueError('Counts differ from the manuscript')
