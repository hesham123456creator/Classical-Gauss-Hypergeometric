# Chapter 5 — Frobenius Solutions at Infinity

## 1. Objective

This chapter investigates the local behavior at infinity of the classical Gauss hypergeometric differential equation. The analysis uses the transformation \(w=1/z\), the Frobenius method, and reduction of order.

The principal example is

\[
a=1,\qquad b=2,\qquad c=4.
\]

The objective is to derive two linearly independent solutions, establish their Wronskian, and verify the results symbolically and numerically.

## 2. Transformation of the Differential Equation

The classical Gauss equation is

\[
z(1-z)y''+[c-(a+b+1)z]y'-aby=0.
\]

Introduce

\[
w=\frac1z,\qquad Y(w)=y(1/w).
\]

By the chain rule,

\[
y'=-w^2Y',
\qquad
y''=w^4Y''+2w^3Y'.
\]

Substitution and simplification give

\[
\boxed{
w^2(w-1)Y''
+w[(a+b-1)+(2-c)w]Y'
-abY=0.
}
\]

## 3. Indicial Equation and Frobenius Recurrence

Assume a Frobenius expansion

\[
Y(w)=w^r\sum_{n=0}^{\infty}A_nw^n,
\qquad A_0\ne0.
\]

The indicial equation is

\[
-r(r-1)+(a+b-1)r-ab=0.
\]

It factors as

\[
\boxed{(r-a)(r-b)=0.}
\]

Therefore, the exponents at infinity are \(a\) and \(b\), expressed in the variable \(w=1/z\).

The recurrence relation is

\[
\boxed{
(n+r-a)(n+r-b)A_n
=(n+r-1)(n+r-c)A_{n-1}.
}
\]

## 4. Particular Case: \(a=1,\ b=2,\ c=4\)

The transformed equation becomes

\[
w^2(w-1)Y''+w(2-2w)Y'-2Y=0.
\]

The indicial equation is

\[
(r-1)(r-2)=0.
\]

Thus,

\[
r_1=1,\qquad r_2=2.
\]

The exponents differ by an integer, so resonance must be considered.

### 4.1 First solution

For \(r=2\), the recurrence reduces to

\[
n(n+1)A_n=(n+1)(n-2)A_{n-1}.
\]

With \(A_0=1\),

\[
A_1=-1,\qquad A_2=0.
\]

All subsequent coefficients vanish. Hence

\[
Y_1(w)=w^2(1-w).
\]

Returning to \(z\),

\[
\boxed{
y_1(z)=\frac{z-1}{z^3}.
}
\]

### 4.2 Resonance in the second branch

For \(r=1\), the recurrence becomes

\[
n(n-1)A_n=n(n-3)A_{n-1}.
\]

At \(n=1\), this gives

\[
0=-2A_0,
\]

which contradicts \(A_0\ne0\).

Consequently, the ordinary Frobenius series for this branch fails, indicating the need for a logarithmic contribution in the second independent solution.

## 5. Second Solution by Reduction of Order

Write the transformed equation in standard form:

\[
Y''+P(w)Y'+Q(w)Y=0,
\]

where

\[
P(w)=-\frac2w.
\]

Given the first solution

\[
Y_1(w)=w^2(1-w),
\]

the reduction-of-order formula gives

\[
Y_2(w)=Y_1(w)
\int\frac{e^{-\int P(w)\,dw}}{Y_1(w)^2}\,dw.
\]

Since

\[
e^{-\int P(w)\,dw}=w^2,
\]

we obtain

\[
Y_2(w)=w^2(1-w)
\int\frac{dw}{w^2(1-w)^2}.
\]

Using partial fractions,

\[
\frac1{w^2(1-w)^2}
=
\frac1{w^2}+\frac2w+\frac2{1-w}
+\frac1{(1-w)^2}.
\]

Integration gives

\[
-\frac1w+2\ln w-2\ln(1-w)
+\frac1{1-w}.
\]

Thus,

\[
Y_2(w)=w^2(1-w)
\left[
-\frac1w+\frac1{1-w}
+2\ln\left(\frac{w}{1-w}\right)
\right].
\]

Returning to \(z\), one convenient choice of the second solution is

\[
\boxed{
y_2(z)=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
}
\]

For the real-valued analysis, the domain is \(z>1\).

For complex \(z\), a consistent branch of the logarithm must be selected. Changing the branch adds a constant multiple of \(y_1\).

## 6. Wronskian and Linear Independence

The Wronskian in the \(w\)-variable is

\[
W_w(Y_1,Y_2)=w^2.
\]

Because

\[
\frac{dw}{dz}=-w^2,
\]

the Wronskian in the original variable is

\[
W_z(y_1,y_2)
=
\frac{dw}{dz}W_w(Y_1,Y_2).
\]

Therefore,

\[
\boxed{
W_z(y_1,y_2)=-w^4=-\frac1{z^4}.
}
\]

Since this Wronskian is nonzero for \(z>1\), the two solutions are linearly independent on this domain.

The general solution is

\[
\boxed{
y(z)=C_1\frac{z-1}{z^3}
+C_2\left[
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1)
\right].
}
\]

## 7. Asymptotic Behavior at Infinity

For the first solution,

\[
y_1(z)=\frac1{z^2}-\frac1{z^3}.
\]

Consequently,

\[
\boxed{
\lim_{z\to\infty}z^2y_1(z)=1.
}
\]

For the second solution,

\[
y_2(z)=-\frac1z+O\left(\frac{\ln z}{z^2}\right).
\]

Hence,

\[
\boxed{
\lim_{z\to\infty}zy_2(z)=-1.
}
\]

The two independent solutions therefore exhibit distinct leading-order decay rates.

## 8. Symbolic Verification

The script

`scripts/chapter5/verify_second_solution_at_infinity.py`

uses SymPy to verify the differential equation and Wronskian identity exactly.

Results:

| Test | Result |
|---|---|
| First solution ODE residual | 0 |
| Second solution ODE residual | 0 |
| Wronskian error | 0 |
| Overall symbolic verification | PASS |

These exact symbolic identities provide independent computational confirmation of the analytical derivations.

## 9. High-Precision Numerical Verification

The script

`scripts/chapter5/verify_second_solution_high_precision.py`

uses mpmath with 100 decimal digits of working precision.

The test points are

\[
z=1.2,\ 1.5,\ 2,\ 3,\ 5,\ 10,\ 20.
\]

The tolerance is

\[
10^{-80}.
\]

Reported maximum errors:

| Quantity | Maximum absolute error |
|---|---:|
| First solution ODE residual | \(1.78591779887855\times10^{-102}\) |
| Second solution ODE residual | \(1.42873423910284\times10^{-101}\) |
| Wronskian identity | \(3.57183559775711\times10^{-102}\) |

All tests passed.

These results are high-precision numerical evidence, not a substitute for a rigorous interval-arithmetic certificate.

## 10. Graphical Verification

The plotting script is

`scripts/chapter5/plot_solutions_at_infinity.py`.

It generates three figures.

### Figure 1 — Fundamental solutions

File: `figures/chapter5/solutions_at_infinity.png`

Displays both independent solutions over the real domain \(z>1\).

### Figure 2 — Asymptotic behavior

File: `figures/chapter5/asymptotic_behavior_at_infinity.png`

Illustrates the limiting behavior of \(z^2y_1(z)\) and \(zy_2(z)\).

### Figure 3 — Wronskian verification

File: `figures/chapter5/wronskian_at_infinity.png`

The analytical derivative formulas are evaluated numerically, and the Wronskian is computed as

\[
W_{\mathrm{num}}(z)
=y_1(z)y_2'(z)-y_1'(z)y_2(z).
\]

It is compared with the theoretical expression

\[
W(z)=-\frac1{z^4}.
\]

Double-precision results:

- Maximum absolute error: \(2.220446\times10^{-16}\).
- Mean absolute error: \(1.997469\times10^{-18}\).

The graph therefore provides numerical evidence of excellent agreement with the exact Wronskian identity.

## 11. Project Files

The Chapter 5 work is organized as follows:

```text
theory/chapter5/
    frobenius_at_infinity.md

proofs/chapter5/
    second_solution_at_infinity.md

scripts/chapter5/
    verify_second_solution_at_infinity.py
    verify_second_solution_high_precision.py
    plot_solutions_at_infinity.py

documentation/chapter5/
    second_solution_symbolic_verification.md
    second_solution_high_precision_verification.md
    chapter5_complete_report.md

figures/chapter5/
    solutions_at_infinity.png
    asymptotic_behavior_at_infinity.png
    wronskian_at_infinity.png
```

## 12. Final Conclusion

For the Gauss hypergeometric differential equation with

\[
(a,b,c)=(1,2,4),
\]

the Frobenius analysis at infinity yields the independent solutions

\[
\boxed{
y_1(z)=\frac{z-1}{z^3}
}
\]

and

\[
\boxed{
y_2(z)=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
}
\]

The second solution is obtained by reduction of order after the ordinary Frobenius series encounters a resonance obstruction.

The Wronskian is

\[
\boxed{W(y_1,y_2)=-\frac1{z^4}\ne0,\qquad z>1.}
\]

The analytical derivations, exact symbolic verification, high-precision numerical tests, and graphical checks are mutually consistent.

**Chapter 5 result:** The fundamental system at infinity has been derived and verified on the real domain \(z>1\).
