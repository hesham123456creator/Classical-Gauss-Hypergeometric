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

For real arguments, we take \(z>1\). For complex arguments, a consistent branch of the logarithm is understood on the chosen domain.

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

The expected identity is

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

Their Wronskian is

\[
W(y_1,y_2)=-\frac1{z^4}.
\]

In particular,

\[
W(y_1,y_2)\ne0\qquad(z>1).
\]

Consequently, the two solutions form a fundamental system on the real interval \(z>1\).

For complex arguments, the corresponding conclusion holds on a connected domain where the chosen logarithm branch is analytic and the differential equation is nonsingular.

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

## 8. Supporting numerical and graphical investigations

The independent high-precision numerical verification is documented in:

`documentation/chapter5/second_solution_high_precision_verification.md`

It uses mpmath with 100 decimal digits of working precision and checks the differential equation residuals and Wronskian identity at seven test points.

The graphical investigation is implemented in:

`scripts/chapter5/plot_solutions_at_infinity.py`

The generated figures are:

- `figures/chapter5/solutions_at_infinity.png`
- `figures/chapter5/asymptotic_behavior_at_infinity.png`
- `figures/chapter5/wronskian_at_infinity.png`

### Updated Wronskian visualization

The third figure now contains two panels:

1. **Signed Wronskian comparison:** compares the numerically computed Wronskian
   \[
   W_{\mathrm{num}}(z)=y_1(z)y_2'(z)-y_1'(z)y_2(z)
   \]
   with the theoretical expression
   \[
   W(z)=-\frac{1}{z^4}.
   \]

2. **Absolute numerical error:** displays
   \[
   E(z)=|W_{\mathrm{num}}(z)-W(z)|.
   \]

The double-precision graphical verification gives:

- Maximum absolute error: \(2.220446\times10^{-16}\).
- Mean absolute error: \(1.997469\times10^{-18}\).

The numerical and graphical results provide independent computational support for the analytical derivation. They do not replace the exact symbolic proof of the Wronskian identity and linear independence.

## 9. Final status

The symbolic verification of the two solutions at infinity is complete.

- Exact ODE residuals: PASS.
- Exact Wronskian identity: PASS.
- Linear independence on \(z>1\): established.
- High-precision numerical verification: completed.
- Graphical investigation: completed.

**The symbolic verification report is complete and consistent with the Chapter 5 analytical and numerical documentation.**
