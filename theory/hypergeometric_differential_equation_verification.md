# Numerical Verification of the Gauss Hypergeometric Differential Equation

## 1. Objective

We numerically verify that the Gauss hypergeometric function

\[
y(z)={}_2F_1(a,b;c;z)
\]

satisfies the differential equation

\[
z(1-z)y''(z)+[c-(a+b+1)z]y'(z)-aby(z)=0.
\]

We use the parameters

\[
a=1,\qquad b=2,\qquad c=4.
\]

## 2. Numerical Method

The verification uses Python and the `mpmath` library with 80 decimal digits of working precision.

The derivatives are evaluated using the identities

\[
y'(z)=\frac{ab}{c}
{}_2F_1(a+1,b+1;c+1;z),
\]

and

\[
y''(z)=
\frac{ab(a+1)(b+1)}{c(c+1)}
{}_2F_1(a+2,b+2;c+2;z).
\]

The differential-equation residual is defined by

\[
R(z)=z(1-z)y''(z)
+[c-(a+b+1)z]y'(z)-aby(z).
\]

We evaluate the absolute residual

\[
|R(z)|
\]

at several points in the interval \(0<z<1\).

## 3. Numerical Results

The test points are

\[
z=0.1,\ 0.25,\ 0.5,\ 0.75,\ 0.9.
\]

The independent series-based verification produced the following results:

| \(z\) | Absolute residual |
|---:|---:|
| 0.10 | \(5.8522\times10^{-77}\) |
| 0.25 | \(5.1020\times10^{-77}\) |
| 0.50 | \(2.0564\times10^{-76}\) |
| 0.75 | \(8.6878\times10^{-76}\) |
| 0.90 | \(6.0408\times10^{-75}\) |

The maximum residual is approximately

\[
6.0408\times10^{-75}.
\]

The prescribed tolerance is

\[
\varepsilon=10^{-70}.
\]

Therefore, the numerical verification passes.

## 4. Graphical Verification

The figure

`figures/hypergeometric_differential_equation.png`

contains four panels:

1. The hypergeometric function \(y(z)\).
2. Its first derivative \(y'(z)\).
3. Its second derivative \(y''(z)\).
4. The absolute differential-equation residual.

The plotted residuals remain below the tolerance \(10^{-70}\).

The figure illustrates the behavior of the function and its derivatives and provides a visual check of the differential equation.

## 5. Interpretation

For the selected parameters, the numerical residuals are extremely small and remain below the prescribed tolerance.

This provides strong high-precision numerical evidence that

\[
{}_2F_1(1,2;4;z)
\]

satisfies the Gauss hypergeometric differential equation on the tested interval.

The numerical verification complements the analytical proof established independently from the power-series coefficient recurrence.

**Numerical verification: PASS.**

## 6. Important Numerical Qualification

The calculations use arbitrary-precision arithmetic, but the numerical residuals are not accompanied by rigorous interval error bounds.

Consequently, the results should be interpreted as high-precision numerical verification rather than a formal computer-assisted proof.

The analytical proof remains the mathematical justification of the differential equation.
