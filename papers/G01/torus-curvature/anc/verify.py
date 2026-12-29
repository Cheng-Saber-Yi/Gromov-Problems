"""Verify the Euclidean radial metric certificates using Python 3.9+."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
import json
from math import comb, prod
from pathlib import Path

from bernstein import Polynomial, bernstein, chebyshev, prove_positive


def power(p, exponent):
    value = Polynomial.of(1)
    for _ in range(exponent):
        value *= p
    return value


def elementary(values, order):
    return sum(prod(group) for group in combinations(values, order))


def fields_from(data, x, z, n):
    degree = data["ds"]
    z_values = chebyshev(z, data["dt"])
    if "coef" in data:
        count, denominator = len(data["coef"]), data["scale"]
        numbers = [coefficient for row in data["coef"] for coefficient in row]
    else:
        count, denominator = data.get("order", n-1)+1, data["denominator"]
        numbers = data["numerators"]
    coefficients = iter(numbers)
    if data.get("basis") == "half":
        shifted = chebyshev(2*x-1, degree-1)
        basis = ([Polynomial.of(1)]+[x*x*p for p in shifted[:-1]],
                 [x*p for p in shifted])
    else:
        ordinary = chebyshev(x, degree)
        basis = ordinary[::2], ordinary[1::2]
    fields = [sum((Q(next(coefficients),denominator)*p*q
        for p in basis[r%2] for q in z_values), Polynomial.of(0))
        for r in range(count)]
    if next(coefficients,None) is not None:
        raise ValueError("Unused Newton coefficients")
    return fields


def weight_from(data, v, radius, lens_scale):
    if "controls" in data:
        controls = [Q(b,10**8) for b in data["controls"]]
        if 1+min(0,min(controls))*lens_scale<=0:
            raise ValueError("The control values do not certify a positive metric")
        def expand(values):
            degree = len(values)-1
            return sum((b*comb(degree,i)*power(v,i)*power(1-v,degree-i)
                for i,b in enumerate(values)),Polynomial.of(0))
        difference = [(len(controls)-1)*(hi-lo) for lo,hi in zip(controls,controls[1:])]
        return expand(controls), 2/radius**2*expand(difference), min(controls)<0
    exponent = data.get("exponent",0)
    b = Q(data.get("B",0))
    if b<0 or exponent<0:
        raise ValueError("Expected a nonnegative radial power weight")
    return (b*power(1-v,exponent),
            -2*b*exponent/radius**2*power(1-v,max(0,exponent-1)),False)


def check(data, margin, verbose=False):
    n = data.get("n",3)
    radius = Q(data["R"])
    lens_scale = (radius-1)**2
    x, z = Polynomial({(1,0):1}), Polynomial({(0,1):1})
    s, t = radius*x, lens_scale/2*(1+z)
    radial = (s*s+t)*(1/radius**2)
    weight, derivative, mixed = weight_from(data,radial,radius,lens_scale)
    stretch = 1+weight*t
    newton = fields_from(data,x,z,n)
    inverse_c = Q(n-2,4*(n-1))
    on_lens = 2/lens_scale*z*(lens_scale-(s-1)*(s-1))-1

    def directional(others):
        return sum((a*elementary(others,r) for r,a in enumerate(newton)),Polynomial.of(0))

    rects = []
    for k in (-1,1):
        for positives in range(n):
            others = [-1]*(n-1-positives)+[1]*positives
            curvatures = [k]+others
            trace = sum(a*((n-r)*elementary(curvatures,r)+
                (r+1)*s*elementary(curvatures,r+1)) for r,a in enumerate(newton))
            u = directional(others)
            along = 1+s*k
            a = [1+s*j for j in others]
            radial_coefficient = weight*along+derivative*t*Q(1,2)
            scalar = 2*(stretch*stretch*elementary(others,2)
                +stretch*weight*elementary(a,2)
                +stretch*k*sum(others)+radial_coefficient*sum(a))
            unwarped_drift = -k/radius*u.derivative(0)+4/lens_scale*along*u.derivative(1)
            polynomial = (scalar+stretch*(trace+t*unwarped_drift-
                inverse_c*t*u*u-margin)-t*radial_coefficient*u)
            tests = [polynomial]
            if mixed and -k in others:
                complementary = curvatures.copy()
                complementary.remove(-k)
                diff = u-directional(complementary)
                tests.append(polynomial+weight*t*t*diff*diff*inverse_c*Q(1,4))
            for p in tests:
                count,depth = prove_positive(bernstein(p.replace_second(on_lens)))
                rects.append(count)
                if verbose:
                    print(k,positives,count,depth,flush=True)
    return rects


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files",type=Path,nargs="+")
    parser.add_argument("--margin",type=Q,default=Q(1,1000))
    parser.add_argument("--verbose",action="store_true")
    args = parser.parse_args()
    for file in args.files:
        counts = check(json.loads(file.read_text()),args.margin,args.verbose)
        print(file.name, "verified:", counts, "total:",sum(counts),flush=True)
