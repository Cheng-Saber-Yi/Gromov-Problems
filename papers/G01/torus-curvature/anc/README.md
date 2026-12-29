# Supplementary material: exact verification of the curvature certificates

This directory contains the original rational coefficient tables and two implementations of the arithmetic part of the proofs. The primary checker covers every certificate in the dimension table, both constructions at radius 10/3 and the conditional mean-curvature estimates. The second implementation checks the three-dimensional certificate at radius 167/50 independently. A Chinese guide is available as `README.zh.md`.

## Running the checks

Run these commands from the directory containing this file. The first command requires Python 3.9 or later and uses only the standard library. It exits successfully after validating the dimension, radius, number of inequalities and subdivision counts for every manifest entry.

```sh
python3 check_all.py
```

For a separate implementation of the three-dimensional main bound, run the following in a Python environment with SymPy installed. The implementation was tested with Python 3.12.14 and SymPy 1.14.0. Both implementations use exact integer and rational arithmetic.

```sh
python3 independent_3d.py
```

The two programs read the same raw coefficient table. The independent program constructs the Newton coefficients in a SymPy polynomial ring and evaluates the Gauss terms for the three principal planes separately. It implements the conversion to Bernstein coefficients and the midpoint subdivision independently of the primary checker.

## Expected results

| Certificate group | Coefficient tables | Polynomial inequalities | Terminal rectangles |
| --- | ---: | ---: | ---: |
| Dimension table, 3 through 11 | 9 | 130 | 1,374 |
| Intermediate three-dimensional bounds | 7 | 46 | 1,977 |
| Conditional mean-curvature bounds | 2 | 24 | 252 |
| **All groups** | **18** | **200** | **3,603** |

The intermediate group contains two certificates at radius 10/3. The strictly positive weight requires 354 terminal rectangles, and the signed weight requires 372. The mean-curvature conditions at radii 71/20 and 96/25 require 97 and 155 rectangles, respectively. To run the groups or inspect the individual checks at radius 167/50, use

```sh
python3 check_all.py --group main
python3 check_all.py --group stages
python3 check_all.py --group mean
python3 verify.py --verbose --margin 1/100000 data/n3.json
```

Both three-dimensional implementations give the following terminal-rectangle counts at radius 167/50.

```text
96  83  49  105  68  183  126  58  45  18
```

There are ten inequalities and 831 terminal rectangles in total. The counts are ordered first by the sign of the distinguished principal curvature (negative, then positive), then by the number of positives among the remaining two curvatures. A mixed-direction test follows an axial test whenever both signs occur. On each terminal rectangle the positivity test applies after subtraction of the specified margin multiplied by the radial metric factor. At this radius the margin is 1/100000, and the radial weight control values yield a lower bound of 126799/250000 for the metric factor.

## Data and algorithms

`manifest.json` records the relative filename in `data/`, the dimension, the radius, the strict margin and the expected counts. In the main three-dimensional table, `controls` contains the numerators of the Bernstein coefficients for the radial weight in the variable 2h/R², with common denominator 100,000,000. The field coefficients specify the Chebyshev expansions and their common denominator. Other certificates may specify a radial power weight through `B` and a nonnegative integer `exponent`. The two mean-curvature data files include `minimum_trace`, either zero or 3/R.

For the dimension table and the intermediate bounds, `verify.py` constructs the axial polynomials and the mixed-direction corrections on the half-domain. It parametrizes that domain by the unit square. The arithmetic module `bernstein.py` expresses each polynomial in the tensor-product Bernstein basis, whose nonnegative terms sum to one. If every coefficient is strictly positive, the polynomial is positive on the whole rectangle, including its boundary. Otherwise the program subdivides at the midpoint, starting with x at depth zero and alternating between x and y at successive depths. The published rectangle counts use this order. For the restricted trace bounds, `verify_mean.py` uses the corresponding one-sided radial domain and checks the extreme points in the allowed trace region. The main manuscript gives the geometric and spectral reductions that justify these algebraic tests.

## Data attached to the PDF

Run pdfLaTeX twice on main.tex from the source root with anc/ in place. The PDF then embeds manifest.json and all 18 original JSON tables. To use the extracted copies, place manifest.json here and the other 18 files in data/ with their original names. The checking programs are supplied in the source archive.

## Comparing the torus bounds in Section S9 of the supplement

Run `python3 compare_bessel.py` from this directory. The program uses the standard library and exact fractions. It bounds the first positive Bessel zeros by the alternating series and a one-variable Bernstein calculation. It verifies the comparisons in dimensions 3 to 17 and the arithmetic at the starting point of the argument for higher dimensions. The comparison concerns the torus bound in Section S9 of the supplement. These checks are separate from the 200 radial and trace tests.

For dimensions 5 through 8, `nr` is the highest Newton index and equals the number of rows in `coef` minus one. The primary verifier reads this number directly from the row count.
