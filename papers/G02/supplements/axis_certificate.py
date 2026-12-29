"""Rational interval certificate on the three symmetry axes. Run with Python 3."""
from fractions import Fraction
from math import isqrt, factorial
from functools import lru_cache

G = 10**24

def down(a, b):
    return a // b

def up(a, b):
    return -((-a) // b)

class I:
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __add__(self, y):
        y = number(y)
        return I(self.lo + y.lo, self.hi + y.hi)
    __radd__ = __add__

    def __sub__(self, y):
        return self + (-number(y))

    def __rsub__(self, y):
        return number(y) + (-self)

    def __mul__(self, y):
        y = number(y)
        v = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(down(min(v), G), up(max(v), G))
    __rmul__ = __mul__

    def __truediv__(self, y):
        y = number(y)
        assert y.lo > 0
        return self * I(down(G*G, y.hi), up(G*G, y.lo))

    def __rtruediv__(self, y):
        return number(y) / self

def number(x):
    if isinstance(x, I):
        return x
    q = Fraction(x)
    return I(down(G*q.numerator, q.denominator), up(G*q.numerator, q.denominator))

def sqrt(x):
    x = number(x)
    return I(isqrt(G*x.lo), isqrt(G*x.hi)+1)

def sincos(q):
    q = Fraction(q)
    pol = [sum((-1)**i*q**(2*i+k)/factorial(2*i+k) for i in range(13)) for k in (1, 0)]
    return [I(number(a).lo-1, number(a).hi+1) for a in pol]

def log_reduced(x):
    # x in [1,2]. Tail after the term with denominator 51 is < 1/G.
    u = (x-1)/(x+1)
    v, u2, s = u, u*u, number(0)
    for j in range(26):
        s += v/(2*j+1)
        v = v*u2
    p = 2*s
    return I(p.lo, p.hi+1)

log2 = log_reduced(number(2))

@lru_cache(8192)
def log_point(n):
    assert n > 0
    m, den, k = n, G, 0
    while m < den:
        m *= 2
        k -= 1
    while m >= 2*den:
        den *= 2
        k += 1
    return log_reduced(number(Fraction(m, den))) + k*log2

def log(x):
    return I(log_point(x.lo).lo, log_point(x.hi).hi)

a = number('-.020226')
k0 = number('-.068565')
c1, c2 = number('1.0002'), number('1.025')
rings = [(*sincos(p), number(w)) for p,w in [('.16','.101635'),('.236','.027293')]]
edge = 1/sqrt(3)
directions = [[1]+[-number(1)/3]*3, [-1]+[number(1)/3]*3, [edge,edge,-edge,-edge]]

def evaluate(x, b, u):
    D = x+a*x*x+k0
    first = (1+2*a*x)*b
    second = -x+2*a*(b*b-x*x)
    terms = [(c2, number('.091841'), -x, -b)]
    for B,A,w in rings:
        for v in u:
            terms.append((c1,w,B*x+A*b*v,B*b-A*x*v))
    for c,w,s,ds in terms:
        s = I(max(s.lo,-G),min(s.hi,G))
        l = log((c-s)/c)
        f1 = l-s/(c-s)
        D += w*(c+s*l)
        first += w*f1*ds
        second -= w*((2*c-s)/((c-s)*(c-s))*ds*ds+f1*s)
    return D, first, second

def chart(t, sign):
    den = 1+t*t
    return sign*(1-t*t)/den, 2*t/den

def axes_check():
    for sign in (-1,1):
        for u in directions:
            def box(i, depth):
                t = I(down(i*G, 2**depth), up((i+1)*G, 2**depth))
                x,b = chart(t, sign)
                D,d1,d2 = evaluate(x,b,u)
                # On the entire cap 0 <= t <= 1/16 in the northern chart
                # use strict concavity and the zero derivative at its pole.
                if sign==1 and t.hi<=G//16:
                    if d2.hi<0:
                        return 1
                elif D.hi<0 or d1.lo>0:
                    return 1
                assert depth<20
                return box(2*i,depth+1)+box(2*i+1,depth+1)
            # Split once into sixteenths so boxes never straddle the cap cutoff.
            print('axis', sign, sum(box(i,4) for i in range(16)))

if __name__ == '__main__':
    axes_check()
    d0 = evaluate(number(1)/4,sqrt(15)/4,directions[0])[0]
    dn = evaluate(number(1),number(0),directions[0])[0]
    ds = evaluate(number(-1),number(0),directions[0])[0]
    assert d0.hi < number('-.005').lo
    assert ds.hi < number('-.83').lo and dn.lo > number('1.44').hi
    for axis in directions:
        dhalf = evaluate(number(1)/2,sqrt(3)/2,axis)[0]
        assert dhalf.lo > number('.66').hi
    print('values at simplex, poles, and half-height passed')
