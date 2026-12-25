
# Chapter 5 — Symbolic Verification of the Second Solution at Infinity

## 1. Objective

This report records the independent symbolic verification of the two local solutions obtained for the Gauss hypergeometric differential equation with

\[
a=1,\qquad b=2,\qquad c=4.
\]

The differential equation is

\[
z(1-z)y''+4(1-z)y'-2y=0.
\]

The objective is to verify that both derived solutions satisfy the equation and that their Wronskian has the predicted value.

## 2. Analytical solutions

The first solution is

\[
\boxed{y_1(z)=\frac{z-1}{z^3}.}
\]

The second independent solution, derived by reduction of order, is

\[
\boxed{
y_2(z)=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
}
\]

For the real logarithm, we take \(z>1\). For complex arguments, a consistent logarithm branch is understood.

## 3. Verification method

The original differential operator is

\[
\mathcal L[y]
=
z(1-z)y''+4(1-z)y'-2y.
\]

The symbolic verification was performed using SymPy 1.14.0.

The following quantities were evaluated and simplified exactly:

\[
R_1(z)=\mathcal L[y_1],
\]

\[
R_2(z)=\mathcal L[y_2].
\]

The Wronskian was calculated as

\[
W(y_1,y_2)
=
y_1y_2'-y_2y_1'.
\]

The expected identity was

\[
W(y_1,y_2)=-\frac1{z^4}.
\]

## 4. Exact symbolic results

### First solution

\[
\boxed{R_1(z)=0.}
\]

Result: PASS.

### Second solution

\[
\boxed{R_2(z)=0.}
\]

Result: PASS.

### Wronskian

SymPy returned

\[
\boxed{W(y_1,y_2)=-\frac1{z^4}.}
\]

The difference between the computed and expected expressions is

\[
\boxed{
W(y_1,y_2)+\frac1{z^4}=0.
}
\]

Result: PASS.

## 5. Verification summary

| Verification | Result |
|---|---|
| First solution satisfies the ODE | PASS |
| Second solution satisfies the ODE | PASS |
| Wronskian identity | PASS |
| Overall symbolic verification | PASS |

All three checks returned exact zero residuals.

## 6. Mathematical conclusion

The two functions

\[
y_1(z)=\frac{z-1}{z^3}
\]

and

\[
y_2(z)=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1)
\]

are exact solutions of the differential equation on their common domain.

Since

\[
W(y_1,y_2)=-\frac1{z^4}\ne0
\qquad (z\ne0),
\]

they are linearly independent.

Consequently, they form a fundamental system of solutions on any connected domain avoiding the singularities and logarithmic branch cut.

## 7. Reproducibility

The verification script is:

`scripts/chapter5/verify_second_solution_at_infinity.py`

Software:

- Python
- SymPy 1.14.0

Execution command:

```bash
.venv/bin/python scripts/chapter5/verify_second_solution_at_infinity.py
```

The script returned:

`OVERALL RESULT: PASS`

## 8. Next stage

The next stage is an independent high-precision numerical verification using mpmath, followed by graphical representations of the two solutions and their Wronskian.
