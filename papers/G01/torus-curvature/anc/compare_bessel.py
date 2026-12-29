"""Rational checks for the comparison in Section S9 of the supplement. Python 3.9+."""
from fractions import Fraction as Q
from math import comb

def terms(n, x, degree):
    """Coefficients of P_degree(Y*z), in increasing powers of z."""
    nu = Q(n - 1, 2)
    y = x * x / 4
    if y >= 26 * (nu + 26):
        raise ArithmeticError("Alternating tail needs another estimate")
    coefficients = [Q(1)]
    for i in range(1, degree + 1):
        coefficients.append(-coefficients[-1] * y / (i * (nu + i)))
    return coefficients


def check():
    radii = (Q(167, 50), Q(33, 10), Q(7, 2), Q(18, 5), Q(19, 5), Q(4))
    for n, radius in enumerate(radii, 3):
        x = (1 + radius) * Q(333, 212)
        upper = sum(terms(n, x, 26))
        if upper >= -Q(1, 100):
            raise ArithmeticError((n, upper))
        print(n, "P_26(Y) < -1/100")
    for n in range(9, 18):
        x = Q(99, 14) if n <= 11 else Q(286, 35)
        coefficients = terms(n, x, 25)
        for j in range(26):
            a = sum(coefficients[i] * Q(comb(j, i), comb(25, i))
                    for i in range(j + 1))
            if a <= Q(1, 50):
                raise ArithmeticError((n, j, a))
        print(n, "all 26 Bernstein coefficients > 1/50")
    v = Q(7, 22) * 17 - 1
    if not (Q(21, 5)**2 > Q(171, 10) and v > 0 and
            v**2 > Q(181, 10) and 2 * v * Q(7, 22) > 1):
        raise ArithmeticError("Endpoint comparison failed")
    print("Rational comparisons for Section S9 of the supplement passed.")


if __name__ == "__main__":
    check()

