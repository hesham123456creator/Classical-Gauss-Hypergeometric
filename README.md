# Classical Gauss Hypergeometric Function

## Project Scope

A systematic mathematical study of the classical Gauss hypergeometric function
\[
{}_2F_1(a,b;c;z).
\]

This project focuses first on the classical theory. Generalizations, including
the \(k\)-hypergeometric function, will be considered only after establishing
the classical foundations.

## Research Roadmap

1. Gamma and Beta functions.
2. Definition and convergence of the Gauss hypergeometric series.
3. Special cases and elementary representations.
4. Euler's integral representation.
5. Pfaff's and Euler's transformations.
6. Hypergeometric differential equation.
7. Analytic continuation and singular points.
8. Applications, inequalities, and further research.

## Methodology

- Derive mathematical identities analytically.
- Verify suitable results using high-precision numerical computation.
- Include relevant graphs and visualizations.
- Document assumptions, parameter restrictions, and proofs.
- Distinguish established results from original derivations.

## References

1. NIST Digital Library of Mathematical Functions, Chapter 15:
   https://dlmf.nist.gov/15
2. Andrews, G. E., Askey, R., and Roy, R. (1999).
   *Special Functions*. Cambridge University Press.
3. Erdélyi, A. et al. (1953).
   *Higher Transcendental Functions*, Vol. I. McGraw-Hill.
4. Temme, N. M. (1996).
   *Special Functions: An Introduction to the Classical Functions of Mathematical Physics*. Wiley.
5. Abramowitz, M. and Stegun, I. A. (1964).
   *Handbook of Mathematical Functions*. National Bureau of Standards.

The NIST DLMF is the principal reference for this project.

## Project Status

### Completed Foundations

- Gamma function recurrence.
- Beta-Gamma relationship.
- Gauss hypergeometric series.
- Euler's integral representation.
- Basic special cases.
- Pfaff's transformation.

### Completed Transformation: Euler's Transformation

\[
{}_2F_1(a,b;c;z)
=
(1-z)^{c-a-b}
{}_2F_1(c-a,c-b;c;z).
\]

- Analytical proof using Euler's integral representation.
- 80-digit numerical verification.
- Graphical verification over \(0\leq z\leq0.9\).
- Numerical residual:
  \(1.26506375318766\times10^{-80}\).

### Completed Topic: Gauss Hypergeometric Differential Equation

The function

\[
y(z)={}_2F_1(a,b;c;z)
\]

satisfies

\[
z(1-z)y''(z)
+[c-(a+b+1)z]y'(z)-aby(z)=0.
\]

- Analytical proof using the power-series coefficient recurrence.
- High-precision numerical verification with 80 decimal digits.
- Five test points for \(a=1,\ b=2,\ c=4\).
- Maximum residual in the independent series-based verification:
  approximately \(6.0408\times10^{-75}\).
- Graphical verification of the function, its first two derivatives,
  and the differential-equation residual.
- Maximum plotted residual:
  \(8.43375835458\times10^{-81}\).
- Both numerical checks satisfy the prescribed tolerance.

### Completed Topic: Frobenius Solutions and the Wronskian

For the parameter values \(a=1,\ b=2,\ c=4\), the differential equation becomes

\[
z(1-z)y''+4(1-z)y'-2y=0.
\]

- Classified the singular points \(z=0,1,\infty\) as regular singular points.
- Derived the indicial equation at \(z=0\), obtaining the roots \(r=0,-3\).
- Derived the Frobenius recurrence relation.
- Constructed two linearly independent solutions:

\[
y_1(z)={}_2F_1(1,2;4;z),
\qquad
y_2(z)=\frac{1-z}{z^3}.
\]

- Verified the second solution directly by substitution.
- Derived the Wronskian analytically using Abel's identity:

\[
W(y_1,y_2)(z)=-\frac{3}{z^4}.
\]

- Established the general solution:

\[
y(z)=C_1{}_2F_1(1,2;4;z)
+C_2\frac{1-z}{z^3}.
\]

**Numerical verification:**

- Used mpmath with 80 decimal digits of precision.
- Tested both differential-equation residuals at nine points in \(0.1\leq z\leq0.9\).
- Maximum residual for \(y_1\):
  \(8.4337583545844185795\times10^{-81}\).
- Maximum residual for \(y_2\):
  \(1.4033773902028472516\times10^{-76}\).
- Maximum Wronskian error:
  \(2.1590421387736111563\times10^{-78}\).
- All numerical checks passed the prescribed tolerance of \(10^{-70}\).
- Generated three figures showing the independent solutions, the Wronskian comparison, and the Wronskian error.

Detailed derivations and verification results are available in:
`documentation/frobenius_solutions_verification.md`.

### Next Topic

Analytic continuation and the behavior of the Gauss hypergeometric function near its singular points.
