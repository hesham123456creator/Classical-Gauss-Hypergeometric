# Chapter 5 — High-Precision Numerical Verification at Infinity

## 1. Objective

This report records the high-precision numerical verification of the two independent solutions derived for the Gauss hypergeometric differential equation with

\[
a=1,\qquad b=2,\qquad c=4.
\]

The differential equation is

\[
z(1-z)y''+4(1-z)y'-2y=0.
\]

The objective is to test both solutions and their Wronskian using arbitrary-precision numerical arithmetic.

## 2. Analytical solutions

The first solution is

\[
\boxed{y_1(z)=\frac{z-1}{z^3}.}
\]

The second solution is

\[
\boxed{
y_2(z)=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
}
\]

The numerical tests use real values \(z>1\), where the logarithm is real-valued.

## 3. Numerical methodology

The verification was performed using Python and the mpmath arbitrary-precision library.

Working precision:

\[
\boxed{100\text{ decimal digits}.}
\]

Acceptance tolerance:

\[
\boxed{\varepsilon=10^{-80}.}
\]

The differential operator was evaluated numerically:

\[
\mathcal L[y]
=
z(1-z)y''+4(1-z)y'-2y.
\]

The Wronskian was evaluated as

\[
W(y_1,y_2)
=
y_1y_2'-y_2y_1'.
\]

The expected identity is

\[
\boxed{W(y_1,y_2)=-\frac1{z^4}.}
\]

The derivatives in the high-precision verification script are evaluated using mpmath's arbitrary-precision numerical differentiation.

## 4. Test points

The following seven points were used:

\[
\boxed{
z\in\{1.2,\ 1.5,\ 2,\ 3,\ 5,\ 10,\ 20\}.
}
\]

At each point, the following quantities were calculated:

- Absolute residual of the first solution.
- Absolute residual of the second solution.
- Absolute error in the Wronskian identity.

## 5. Numerical results

The maximum absolute errors over all test points were:

| Quantity | Maximum absolute error |
|---|---:|
| First solution ODE residual | \(1.78591779887855\times10^{-102}\) |
| Second solution ODE residual | \(1.42873423910284\times10^{-101}\) |
| Wronskian error | \(3.57183559775711\times10^{-102}\) |

All three errors are substantially smaller than the prescribed tolerance \(10^{-80}\).

## 6. Verification summary

| Test | Result |
|---|---|
| First solution ODE residual | PASS |
| Second solution ODE residual | PASS |
| Wronskian identity | PASS |
| Overall numerical verification | PASS |

The numerical calculations independently support the analytical and symbolic results.

These computations are high-precision numerical checks, not rigorous interval-arithmetic certificates. The exact symbolic verification and analytical derivation provide the corresponding exact mathematical justification.

## 7. Reproducibility

Script:

`scripts/chapter5/verify_second_solution_high_precision.py`

Execution command:

```bash
.venv/bin/python scripts/chapter5/verify_second_solution_high_precision.py
```

Software:

- Python
- mpmath
- Working precision: 100 decimal digits

Final output:

`OVERALL RESULT: PASS`

## 8. Graphical verification

Three figures were generated using:

`scripts/chapter5/plot_solutions_at_infinity.py`

### Figure 1: Fundamental solutions

File:

`figures/chapter5/solutions_at_infinity.png`

Displays the two linearly independent solutions on the real domain \(z>1\).

### Figure 2: Asymptotic behavior

File:

`figures/chapter5/asymptotic_behavior_at_infinity.png`

Illustrates the limits

\[
\lim_{z\to\infty}z^2y_1(z)=1,
\qquad
\lim_{z\to\infty}zy_2(z)=-1.
\]

### Figure 3: Signed Wronskian and numerical error

File:

`figures/chapter5/wronskian_at_infinity.png`

The updated figure contains two panels.

**Upper panel: Signed Wronskian comparison**

Compares the numerically computed Wronskian

\[
W_{\mathrm{num}}(z)
=y_1(z)y_2'(z)-y_1'(z)y_2(z)
\]

with the theoretical expression

\[
W(z)=-\frac{1}{z^4}.
\]

**Lower panel: Absolute numerical error**

Displays

\[
E(z)=|W_{\mathrm{num}}(z)-W(z)|.
\]

Double-precision numerical results:

- Maximum absolute error: \(2.220446\times10^{-16}\).
- Mean absolute error: \(1.997469\times10^{-18}\).

These results demonstrate excellent floating-point agreement with the analytical Wronskian identity.

The figures provide numerical evidence; the exact symbolic derivation remains the mathematical proof of linear independence.


## 9. Final conclusion

The two analytically derived solutions satisfy the differential equation to extremely high numerical precision.

The Wronskian identity

\[
\boxed{W(y_1,y_2)=-\frac1{z^4}}
\]

is also confirmed numerically.

The agreement between the analytical derivation, exact symbolic verification, and high-precision numerical verification provides strong independent computational support for the fundamental system obtained at infinity.

**The high-precision numerical verification and graphical investigation for Chapter 5 are completed.**
