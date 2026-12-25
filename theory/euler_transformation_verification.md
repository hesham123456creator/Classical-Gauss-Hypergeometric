# Euler's Transformation — Numerical Verification

## 1. Objective

Numerically verify Euler's transformation for the
classical Gauss hypergeometric function.

## 2. Parameters

\[
a=1,\quad b=2,\quad c=4,\quad z=\frac12.
\]

The identity tested is

\[
{}_2F_1(1,2;4;\tfrac12)
=
\frac12{}_2F_1(3,2;4;\tfrac12).
\]

## 3. Computational Environment

| Component | Version |
|---|---|
| Python | 3.12.3 |
| mpmath | 1.4.1 |
| Matplotlib | 3.11.2 |
| NumPy | 2.5.5 |
| Working precision | 80 decimal digits |

## 4. Numerical Method

Both sides were evaluated independently using
the defining hypergeometric power series:

\[
{}_2F_1(a,b;c;z)
=
\sum_{n=0}^{\infty}
\frac{(a)_n(b)_n}{(c)_n n!}z^n.
\]

The recurrence used was

\[
T_{n+1}
=
T_n
\frac{(a+n)(b+n)}{(c+n)(n+1)}z.
\]

Arbitrary-precision arithmetic was maintained
throughout the computation.

## 5. Numerical Results

The original function:

\[
\begin{aligned}
LHS={}&1.3644676665613125739864290850\ldots
\end{aligned}
\]

The transformed expression:

\[
\begin{aligned}
RHS={}&1.3644676665613125739864290850\ldots
\end{aligned}
\]

Absolute residual:

\[
\boxed{
1.26506375318766\times10^{-80}
}
\]

Iteration counts:

| Computation | Iterations |
|---|---:|
| Original series | 255 |
| Transformed series | 269 |

Numerical verification: **PASS**.

## 6. Graphical Verification

The following figure compares both expressions
over the interval \(0\leq z\leq0.9\):

![Euler transformation verification](../figures/euler_transformation_verification.png)

The upper panel shows the overlapping function
values. The lower panel displays the absolute
difference computed using finite-precision arithmetic.

The maximum absolute difference across the plotted
grid was approximately

\[
4.2168792\times10^{-81}.
\]

This is a numerical residual, not a rigorous
uniform error bound.

## 7. Reproducibility

Run the numerical verification:

```bash
python scripts/verify_euler_transformation.py

```
