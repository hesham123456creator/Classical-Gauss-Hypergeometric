# Chapter 8 — Symbolic Verification

## 1. Purpose

This report records the exact symbolic verification of the Frobenius solutions at the regular singular points z = 0 and z = 1 for

\[
z(1-z)y''+4(1-z)y'-2y=0.
\]

The verification was performed using SymPy.

## 2. Verification at z = 0

The two solutions are

\[
y_1(z)={}_2F_1(1,2;4;z),
\qquad
y_2(z)=\frac{1-z}{z^3}.
\]

The symbolic checks give

\[
L_z[y_1]=0,\qquad L_z[y_2]=0,
\]

and

\[
W_z(y_1,y_2)=-\frac{3}{z^4}.
\]

The Wronskian identity was verified exactly, with zero symbolic error.

## 3. Verification at z = 1

Using \(x=1-z\), the transformed equation is

\[
x(1-x)u''-4xu'-2u=0.
\]

The two solutions are

\[
u_1(x)=\frac{x}{(1-x)^3},
\]

and

\[
u_2(x)=\frac{1+x}{(1-x)^2}
+\frac{2x\ln x}{(1-x)^3}.
\]

The symbolic checks give

\[
L_x[u_1]=0,\qquad L_x[u_2]=0,
\]

and

\[
W_x(u_1,u_2)=-\frac{1}{(1-x)^4}.
\]

The Wronskian identity was verified exactly.


## 4. Hypergeometric connection

The elementary representation is

\[
{}_2F_1(1,2;4;1-x)
=
\frac{3(1+x)}{(1-x)^2}
+\frac{6x\ln x}{(1-x)^3}.
\]

Consequently,

\[
{}_2F_1(1,2;4;1-x)=3u_2(x).
\]

SymPy confirmed that the difference between the two sides is identically zero.

## 5. Verification summary

All seven symbolic checks passed:

1. Differential-equation residual for \(y_1\).
2. Differential-equation residual for \(y_2\).
3. Wronskian identity at \(z=0\).
4. Differential-equation residual for \(u_1\).
5. Differential-equation residual for \(u_2\).
6. Wronskian identity at \(z=1\).
7. Exact hypergeometric connection identity.

**Final result: ALL CHECKS PASSED.**

The symbolic verification supports the analytical derivations in
`theory/chapter8/frobenius_solutions_zero_and_one.md`.

## 6. Reproducibility

Run the following command from the repository root:

```bash
python scripts/verify_chapter8_symbolic.py

```
