# Chapter 8 — High-Precision Numerical Verification

## 1. Purpose

This report documents the high-precision numerical verification of the
Frobenius solutions at \(z=0\) and \(z=1\) for

\[
z(1-z)y''+4(1-z)y'-2y=0.
\]

The computations were performed using Python and mpmath with a working
precision of 100 decimal digits.

The test points were

\[
0.1,\quad 0.25,\quad 0.5,\quad 0.75,\quad 0.9.
\]

The acceptance tolerance was

\[
\varepsilon=10^{-80}.
\]

## 2. Verification at z = 0

The numerical residuals of both Frobenius solutions were evaluated
at all five test points.

The largest residuals were:

- For \(y_1\): approximately \(5.71\times10^{-101}\).
- For \(y_2\): approximately \(1.46\times10^{-98}\).

The Wronskian identity

\[
W_z(y_1,y_2)=-\frac{3}{z^4}
\]

was also verified numerically.

The maximum absolute Wronskian error at these points was approximately

\[
2.34\times10^{-97}.
\]

## 3. Verification at z = 1

Using \(x=1-z\), the residuals of

\[
u_1(x)=\frac{x}{(1-x)^3}
\]

and

\[
u_2(x)=\frac{1+x}{(1-x)^2}
+\frac{2x\ln x}{(1-x)^3}
\]

were evaluated at the five test points.

The maximum absolute residuals were approximately:

- For \(u_1\): \(7.75\times10^{-97}\).
- For \(u_2\): \(9.43\times10^{-100}\).

The Wronskian identity

\[
W_x(u_1,u_2)=-\frac{1}{(1-x)^4}
\]

was also verified.

Its maximum absolute error was approximately

\[
1.31\times10^{-95}.
\]

## 4. Hypergeometric connection

The identity

\[
{}_2F_1(1,2;4;1-x)=3u_2(x)
\]

was tested numerically at all five points.

The maximum absolute connection error was approximately

\[
1.41\times10^{-99}.
\]

## 5. Final error summary

The maximum absolute error over all numerical checks was

\[
\boxed{1.31086937931\times10^{-95}}.
\]

The prescribed tolerance was

\[
\varepsilon=10^{-80}.
\]

Since

\[
1.31086937931\times10^{-95}<10^{-80},
\]

all numerical checks satisfy the required accuracy.

**Final result: ALL HIGH-PRECISION CHECKS PASSED.**

## 6. Reproducibility

Run the following command from the repository root:

```bash
python scripts/verify_chapter8_high_precision.py
```
