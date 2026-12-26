# Numerical Verification of Pfaff's Transformations

## 1. Objective

This document records the high-precision numerical verification of the two Pfaff transformations for the Gauss hypergeometric function.

The identities are

\[
{}_2F_1(a,b;c;z)
=
(1-z)^{-a}
{}_2F_1\left(a,c-b;c;\frac{z}{z-1}\right),
\]

and

\[
{}_2F_1(a,b;c;z)
=
(1-z)^{-b}
{}_2F_1\left(c-a,b;c;\frac{z}{z-1}\right).
\]

The analytical derivation is presented separately in `proofs/pfaff_transformation_proof.md`.

## 2. Numerical Parameters

We use

\[
a=1,\quad b=2,\quad c=4,\quad z=\frac12.
\]

The transformed argument is

\[
w=\frac{z}{z-1}=-1.
\]

The first transformation becomes

\[
{}_2F_1\left(1,2;4;\frac12\right)
=
2\,{}_2F_1(1,2;4;-1).
\]

The companion transformation becomes

\[
{}_2F_1\left(1,2;4;\frac12\right)
=
4\,{}_2F_1(3,2;4;-1).
\]

## 3. Computational Environment

- Python 3.12.3
- mpmath 1.3.0
- Working precision: 80 decimal digits
- Verification tolerance: \(10^{-75}\)

All calculations use arbitrary-precision arithmetic.

## 4. Independent Reference Evaluations

The original value

\[
{}_2F_1\left(1,2;4;\frac12\right)
\]

was evaluated independently using:

1. The defining hypergeometric series.
2. Euler's integral representation.
3. `mpmath.hyp2f1`.

The numerical cross-checks gave

\[
|\text{Euler integral}-\text{series}|
\approx 2.10844\times10^{-81},
\]

and

\[
|\text{series}-\texttt{mpmath.hyp2f1}|
\approx 2.10844\times10^{-81}.
\]

These results provide an independent numerical consistency check.

## 5. First Pfaff Transformation

For the selected parameters,

\[
{}_2F_1\left(1,2;4;\frac12\right)
=
2\,{}_2F_1(1,2;4;-1).
\]

The transformed hypergeometric series at \(w=-1\) converges absolutely. Indeed, the magnitude of its \(n\)-th term is

\[
\frac{(1)_n(2)_n}{(4)_n n!}
=
\frac{6}{(n+2)(n+3)}
=
O(n^{-2}).
\]

The numerical verification returned:

- Result: PASS
- Absolute residual: 0.0 at the displayed working precision.

## 6. Companion Pfaff Transformation

For the same parameters,

\[
{}_2F_1\left(1,2;4;\frac12\right)
=
4\,{}_2F_1(3,2;4;-1).
\]

The defining series of the transformed function does not converge at \(w=-1\). The magnitude of its \(n\)-th term is

\[
\frac{(3)_n(2)_n}{(4)_n n!}
=
\frac{3(n+1)}{n+3}
\longrightarrow 3.
\]

Consequently, the companion transformation was evaluated using `mpmath.hyp2f1`, which provides analytic continuation, rather than by direct summation of the divergent defining series.

The numerical verification returned:

- Result: PASS
- Absolute residual: 0.0 at the displayed working precision.

## 7. Interpretation of Numerical Results

Both transformations passed the high-precision numerical verification.

The displayed zero residuals indicate agreement at the available working precision. They should not be interpreted as symbolic proofs or as evidence that the numerical error is exactly zero.

The exact identities are established by the analytical proof in `proofs/pfaff_transformation_proof.md`.

The distinction between direct series evaluation and analytic continuation is particularly important for the companion identity.

## 8. Graphical Verification

The following figure compares the original hypergeometric function with both transformed expressions over the interval

\[
0.01\leq z\leq 0.90.
\]

![Numerical verification of Pfaff's transformations](../figures/pfaff_transformation_verification.png)

The upper panel shows the three expressions overlapping. The lower panel displays their absolute numerical residuals.

For visualization, residuals below \(10^{-85}\) are represented using a plotting floor of \(10^{-85}\). This is a plotting convention and not a rigorous error bound. The small residual variations reflect finite-precision numerical effects.

## 9. Reproducibility

Run the verification script with:

```bash
python scripts/verify_pfaff_transformation.py
```

Generate the figure with:

```bash
python scripts/plot_pfaff_transformation.py
```

## 10. Conclusion

The two Pfaff transformations have been numerically verified for the selected parameter set using 80-decimal-digit arithmetic.

The original function was independently evaluated using its defining series, Euler's integral representation, and `mpmath.hyp2f1`.

The first transformed series converges absolutely at the selected transformed argument. The companion transformed series does not converge there and therefore requires analytic continuation.

The numerical results are consistent with both analytical identities.
