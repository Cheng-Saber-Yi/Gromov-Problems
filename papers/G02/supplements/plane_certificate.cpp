// Interval verification for two-ring tetrahedral disk in S^3.
// Compile with c++ -O3 -std=c++17 -ffp-contract=off (IEEE binary64).
// The variables t,u,v are dyadic box coordinates. On each of 32 latitude
// bands, longest-edge bisection covers [-1,1] x [0,1] x [0,1]. Boxes
// wholly outside the tetrahedral fundamental chamber are discarded.
// The root calls must partition t at -1 + j/16, j=0,...,32.
// No test uses a center evaluation as a substitute for a bound on a box.
#include <algorithm>
#include <limits>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
static_assert(std::numeric_limits<double>::is_iec559 &&
                  std::numeric_limits<double>::digits == 53,
              "This certificate uses IEEE binary64 with round-to-nearest.");
using std::max;
using std::min;
// Relative padding bounds each round-to-nearest result; absolute floor covers zeros.
double lo(double x) {
    return x - (std::abs(x) + 1) * 1e-15;
}
double hi(double x) {
    return x + (std::abs(x) + 1) * 1e-15;
}
struct I {
    double l, h;
    I() : l(0), h(0) {}
    I(double x) : l(lo(x)), h(hi(x)) {}
    I(double a, double b) : l(a), h(b) {}
};
I operator+(I a, I b) {
    return {lo(a.l + b.l), hi(a.h + b.h)};
}
I operator-(I a, I b) {
    return {lo(a.l - b.h), hi(a.h - b.l)};
}
I operator-(I a) {
    return {-a.h, -a.l};
}
I operator*(I a, I b) {
    double x = a.l * b.l, y = a.l * b.h, z = a.h * b.l, t = a.h * b.h;
    return {lo(min(min(x, y), min(z, t))), hi(max(max(x, y), max(z, t)))};
}
I operator/(I a, I b) {
    if (b.l <= 0 && b.h >= 0)
        std::abort();
    return a * I(lo(1 / b.h), hi(1 / b.l));
}
I sq(I a) {
    double x = a.l * a.l, y = a.h * a.h;
    return {a.l * a.h <= 0 ? 0 : lo(min(x, y)), hi(max(x, y))};
}
// log with range reduction, positive argument. 16 terms of atanh. Error from
// arithmetic and truncation padded by 2e-13*(1+|exponent|).
double ln_approx(double x, int &e) {
    double m = 2 * std::frexp(x, &e);
    --e;
    double u = (m - 1) / (m + 1), q = u * u, h = 0;
    for (int k = 15; k >= 0; --k)
        h = 1. / (2 * k + 1) + q * h;
    return e * 0.69314718055994530942 + 2 * u * h;
}
I lg(I x) {
    if (x.l <= 0)
        std::abort();
    int n, m;
    double l = ln_approx(x.l, n), h = ln_approx(x.h, m);
    return {l - 2e-13 * (1 + std::abs(n)), h + 2e-13 * (1 + std::abs(m))};
}
void narrow(I &x, double l, double h) {
    x.l = max(x.l, l);
    x.h = min(x.h, h);
    if (x.l > x.h)
        std::abort();
}
I V(double l, double h) {
    return {l, h};
}
struct Box {
    I t, u, v;
};
struct Mat {
    I a[3][3];
};
bool pd(Mat A) {
    for (int i = 0; i < 3; ++i)
        if (A.a[i][i].l <= 0)
            return false;
    // interval Sylvester
    I *b = A.a[0], *c = A.a[1], *d = A.a[2];
    I det2 = b[0] * c[1] - sq(b[1]);
    if (det2.l <= 0)
        return false;
    return (d[2] * det2 + 2 * b[1] * b[2] * c[2] - b[0] * sq(c[2]) - c[1] * sq(b[2])).l > 0;
}
const I delta = sq(I(1.0002)) - 1, deltas = sq(I(1.025)) - 1;
const I a = -.020226, k = -.068565, z1 = .101635, z2 = .027293, zs = .091841;
const I rt2(1.414213562373094, 1.414213562373096), rt3(1.732050807568876, 1.732050807568879);
// tan(0.16/2) and tan(0.236/2), bounded by dividing the alternating
// sine/cosine Taylor sums through degrees 13/14 and their next terms.
const I pp[2] = {{.080171104708071, .080171104708074}, {.118550744966005, .118550744966009}};
const I bs[] = {2 * pp[0] / (1 + sq(pp[0])), 2 * pp[1] / (1 + sq(pp[1]))};
const I ac[] = {(1 - sq(pp[0])) / (1 + sq(pp[0])), (1 - sq(pp[1])) / (1 + sq(pp[1]))};
const I weights[] = {z1, z2}, beta = -3 * (4 * z1 * bs[0] + 4 * z2 * bs[1] - zs);
const I om[4][3] = {{0, 0, 1},
                    {2 * rt2 / 3, 0, -I(1) / 3},
                    {-rt2 / 3, rt2 *rt3 / 3, -I(1) / 3},
                    {-rt2 / 3, -rt2 *rt3 / 3, -I(1) / 3}};
int test(Box bx, int &why) {
    I t = bx.t, u = bx.u, v = bx.v, h = 1 + sq(t), x = 2 * t / h, b = (1 - sq(t)) / h;
    narrow(x, -1, 1);
    narrow(b, 0, 1);
    // Restrict to angular fundamental chamber.
    // Direction omega=(2u,2v,1-u²-v²)/(1+u²+v²). The other axis
    // coordinates are x=2t/(1+t²) and b=(1-t²)/(1+t²).
    I r = sq(u) + sq(v);
    if (v.l > (rt3 * u).h || (r + rt2 * u).l > 1)
        return 1;
    I den = 1 + r, O[] = {2 * u / den, 2 * v / den, (1 - r) / den};
    I H = k - a * sq(x), L = beta * x + 2 * k + 2 * a * (1 - 2 * sq(x)), D = x + k + a * sq(x),
      df[3] = {(1 + 2 * a * x) * b, 0, 0};
    I A[4][4]{};
    A[0][0] = -2 * a;
    Mat J{};
    J.a[0][0] = -2 * a * sq(b);
#ifdef USE_FACTORED_BOUND
    I W[3] = {1 + 2 * a * x, 0, 0}, plus = k - a * sq(x), minus = plus;
    Mat comp{};
    comp.a[1][1] = comp.a[2][2] = J.a[0][0];
#endif
    for (int j = 0; j < 9; j++) {
        int g = j / 4, i = j % 4;
        I s, omS, m[3], w, c, dl;
        if (j == 8) {
            w = zs;
            c = 1.025;
            dl = deltas;
            s = -x;
            omS = 1 + x;
            m[0] = -b;
            m[1] = m[2] = 0;
        } else {
            w = weights[g];
            c = 1.0002;
            dl = delta;
            I d = om[i][0] * O[0] + om[i][1] * O[1] + om[i][2] * O[2];
            narrow(d, -1, 1);
            I dd = i == 0 ? 2 * r / den : 1 - d;
            omS = 2 * sq(t - pp[g]) / (h * (1 + sq(pp[g]))) + b * ac[g] * dd;
            // intersect with direct coordinate formula
            s = bs[g] * x + ac[g] * b * d;
            s.l = max(s.l, lo(1 - omS.h));
            s.h = min(s.h, hi(1 - omS.l));
            narrow(s, -1, 1);
            m[0] = bs[g] * b - ac[g] * x * d;
            I common = om[i][2] + u * om[i][0] + v * om[i][1];
            m[1] = ac[g] * (om[i][0] - O[0] * common);
            m[2] = ac[g] * (om[i][1] - O[1] * common);
        }
        I cs = c - s;
        cs.l = max(cs.l, (c - 1).l);
        I Flog = lg(cs / c), F = c + s * Flog, dF = Flog - s / cs, B = (2 * c - s) / sq(cs);
        // A is a fixed-ambient-basis lower bound. The multiplier min(4,B.l)
        // is at most the exact B on the box. The omitted terms are positive
        // multiples of outer products. Its compression bounds J from below.
        I pv[4] = {-1, 0, 0, 0};
        if (j < 8) {
            pv[0] = bs[g];
            for (int d = 0; d < 3; d++)
                pv[d + 1] = ac[g] * om[i][d];
        }
#ifdef USE_FACTORED_BOUND
        I ppv = pv[3], sm = s - ppv;
        if (j < 8 && i == 0)
            sm = bs[g] * x + ac[g] * (-2 * sq(t) / h - b * 2 * r / den);
        plus = plus + w * (c + ppv * Flog + s * sm / cs);
        minus = minus + w * (c - ppv * Flog + s * (s + ppv) / cs);
        for (int d = 0; d < 3; d++)
            W[d] = W[d] + w * dF * pv[d];
        I shortB = I(min(550., B.l)) * w;
        for (int d = 0; d < 3; d++) {
            comp.a[d][d] = comp.a[d][d] + shortB * (sq(m[(d + 1) % 3]) + sq(m[(d + 2) % 3]));
            for (int e = d + 1; e < 3; e++)
                comp.a[d][e] = comp.a[d][e] - shortB * m[d] * m[e];
        }
#endif
        I wb = I(min(4., B.l)) * w;
        for (int d = 0; d < 4; d++)
            for (int e = d; e < 4; e++)
                A[d][e] = A[d][e] + wb * pv[d] * pv[e];
        D = D + w * F;
        H = H + w * (c + sq(s) / cs);
        L = L + w * dl * B;
        for (int d = 0; d < 3; d++) {
            df[d] = df[d] + w * dF * m[d];
            for (int e = d; e < 3; e++)
                J.a[d][e] = J.a[d][e] + w * B * (d == e ? sq(m[d]) : m[d] * m[e]);
        }
    }
    // The trace condition is lambda_min(J)+L>0. Positivity of A+L_low*I
    // can certify this on the tangent space. A direct tangent test remains
    // available. Schur steps enclose point Gaussian eliminations.
    Mat T = J;
    for (int d = 0; d < 3; d++)
        T.a[d][d] = T.a[d][d] + L;
    bool ambient = true;
    for (int d = 0; d < 4; d++)
        A[d][d] = A[d][d] + L.l;
    if (L.l <= 0)
        for (int d = 0; d < 4; d++) {
            if (A[d][d].l <= 0) {
                ambient = false;
                break;
            }
            for (int e = d + 1; e < 4; e++)
                for (int f = e; f < 4; f++)
                    A[e][f] = A[e][f] - A[d][e] * A[d][f] / A[d][d];
        }
    if (!ambient && !pd(T)) {
        why = 1;
        return 0;
    }
    if (D.h < 0)
        return 1;
    D.l = max(0., D.l);
    I S = sq(D) + sq(df[0]) + sq(df[1]) + sq(df[2]);
    if ((3 * S - D * (H + L)).l <= 0) {
        why = 3;
        return 0;
    }
    // For D>=0, Q2 for every plane is exactly positivity of Q.
    Mat Q = J;
    I K = S + D * (H - .5 * L);
    for (int d = 0; d < 3; d++)
        for (int e = d; e < 3; e++)
            Q.a[d][e] = (d == e ? K : I(0)) - 1.5 * D * J.a[d][e];
#ifdef USE_FACTORED_BOUND
    if (!pd(Q)) {
        I F = sq(W[0]) + sq(W[1]) + sq(W[2]) - plus * minus + D * L;
        for (int d = 0; d < 3; d++)
            for (int e = d; e < 3; e++)
                comp.a[d][e] = 1.5 * D * comp.a[d][e] + (d == e ? F : I(0));
        if (!pd(comp)) {
            why = 2;
            return 0;
        }
    }
#else
    if (!pd(Q)) {
        why = 2;
        return 0;
    }
#endif
    return 1;
}
uint64_t visits, leaves;
int maxd, count[4];
void recurse(Box b, int d) {
    ++visits;
    int why = 0;
    if (test(b, why)) {
        leaves++;
        return;
    }
    ++count[why];
    maxd = max(maxd, d);
    if (d >= 67) {
        fprintf(stderr, "FAILED %d at %.14g %.14g %.14g\n", why, b.t.l, b.u.l, b.v.l);
        exit(1);
    }
    I *q = &b.t;
    if ((b.u.h - b.u.l) > (q->h - q->l))
        q = &b.u;
    if ((b.v.h - b.v.l) > (q->h - q->l))
        q = &b.v;
    double l = q->l, h = q->h, m = .5 * (l + h);
    *q = V(l, m);
    recurse(b, d + 1);
    *q = V(m, h);
    recurse(b, d + 1);
}
int main(int argc, char **argv) {
    int part = argc > 1 ? atoi(argv[1]) : 0, parts = argc > 2 ? atoi(argv[2]) : 1;
    recurse({V(-1. + 2. * part / parts, -1. + 2. * (part + 1) / parts), V(0, 1), V(0, 1)}, 0);
    printf("part %d/%d, visited %llu leaves %llu depth %d cuts by tests %d %d %d\n", part,
           parts, (unsigned long long)visits, (unsigned long long)leaves, maxd, count[1],
           count[2], count[3]);
}
