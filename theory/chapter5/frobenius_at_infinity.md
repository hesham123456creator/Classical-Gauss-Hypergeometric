# Chapter 5 — Frobenius Analysis at Infinity

## 1. Objective

We investigate the local solutions of the classical Gauss hypergeometric differential equation near its singular point \(z=\infty\).

The starting equation is

\[
z(1-z)y''+[c-(a+b+1)z]y'-aby=0.
\]

Introduce the reciprocal variable

\[
w=\frac1z,\qquad Y(w)=y(1/w).
\]

The point \(z=\infty\) is transformed into \(w=0\).

## 2. Transformation of the differential equation

By the chain rule,

\[
\frac{dy}{dz}=-w^2Y'(w),
\]

and

\[
\frac{d^2y}{dz^2}
=w^4Y''(w)+2w^3Y'(w).
\]

Substitution into the original equation gives

\[
\boxed{
w^2(w-1)Y''
+w[(a+b-1)+(2-c)w]Y'
-abY=0.
}
\]

Thus, \(w=0\) is a regular singular point.

## 3. Indicial equation

Assume a Frobenius solution

\[
Y(w)=\sum_{n=0}^{\infty}A_nw^{n+r},
\qquad A_0\ne0.
\]

The lowest-power terms give

\[
-r(r-1)+(a+b-1)r-ab=0.
\]

After factorization,

\[
\boxed{(r-a)(r-b)=0.}
\]

Therefore, the indicial exponents in the variable \(w=1/z\) are

\[
\boxed{r_1=a,\qquad r_2=b.}
\]

These correspond to the asymptotic behaviors \(z^{-a}\) and \(z^{-b}\).

## 4. Frobenius recurrence relation

Collecting the coefficients of \(w^{n+r-1}\), for \(n\geq1\), gives

\[
\boxed{
(n+r-a)(n+r-b)A_n
=(n+r-1)(n+r-c)A_{n-1}.
}
\]

This recurrence determines the coefficients of the local solution branches, subject to the indicial exponents and any resonance conditions.

## 5. Application to \(a=1,\ b=2,\ c=4\)

The transformed equation is

\[
w^2(w-1)Y''+w(2-2w)Y'-2Y=0.
\]

The indicial equation is

\[
(r-1)(r-2)=0.
\]

Hence,

\[
r_1=1,\qquad r_2=2.
\]

The roots differ by an integer, so resonance must be examined.

### 5.1 The larger exponent branch \(r=2\)

The recurrence becomes

\[
n(n+1)A_n=(n+1)(n-2)A_{n-1}.
\]

For \(n\geq1\),

\[
A_n=\frac{n-2}{n}A_{n-1}.
\]

Choosing \(A_0=1\), we obtain

\[
A_1=-1,\qquad A_2=0.
\]

All subsequent coefficients vanish.

Consequently,

\[
\boxed{Y_1(w)=w^2-w^3=w^2(1-w).}
\]

Returning to the original variable,

\[
\boxed{
y_1(z)=\frac{z-1}{z^3}.
}
\]

This is an exact solution of the original differential equation.

### 5.2 The smaller exponent branch \(r=1\)

The recurrence becomes

\[
n(n-1)A_n=n(n-3)A_{n-1}.
\]

At \(n=1\),

\[
0=-2A_0.
\]

This contradicts the Frobenius condition \(A_0\ne0\).

Therefore, an ordinary Frobenius power series corresponding to \(r=1\) does not exist. A logarithmic second solution is required.

## 6. Construction of the logarithmic second solution

We write the transformed equation in standard form:

\[
Y''+P(w)Y'+Q(w)Y=0,
\]

where

\[
P(w)=-\frac2w,
\qquad
Q(w)=-\frac{2}{w^2(w-1)}.
\]

Since a first solution is known,

\[
Y_1(w)=w^2(1-w),
\]

we use reduction of order:

\[
Y_2(w)=Y_1(w)
\int\frac{\exp\left(-\int P(w)\,dw\right)}
{Y_1(w)^2}\,dw.
\]

Now,

\[
\exp\left(-\int P(w)\,dw\right)=w^2.
\]

Hence,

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
\int\frac{dw}{w^2(1-w)^2}
=
-\frac1w+2\ln w-2\ln(1-w)+\frac1{1-w}.
\]

Therefore, a second independent solution is

\[
\boxed{
Y_2(w)=w^2(1-w)
\left[
-\frac1w+2\ln w-2\ln(1-w)
+\frac1{1-w}
\right].
}
\]

An additive multiple of \(Y_1\) is immaterial, since it does not change linear independence.

## 7. Solutions in the original variable

Substituting \(w=1/z\), on the real domain \(z>1\), we obtain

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

These solutions are real-valued for \(z>1\).

For complex domains, the logarithms must be interpreted using a consistent branch of the complex logarithm, on a domain avoiding the corresponding branch cuts and singularities.

## 8. Wronskian and linear independence

For the transformed equation, Abel's identity gives

\[
W_w(w)=C\exp\left(-\int P(w)\,dw\right)=Cw^2.
\]

With the normalization of the second solution above,

\[
W_w(Y_1,Y_2)=w^2.
\]

Since \(w=1/z\) and \(dw/dz=-1/z^2\),

\[
W_z(y_1,y_2)
=
\frac{dw}{dz}W_w(Y_1,Y_2).
\]

Consequently,

\[
\boxed{
W_z(y_1,y_2)=-\frac1{z^4}.
}
\]

Thus, the Wronskian is nonzero for \(z>1\), proving that the two solutions form a fundamental system on that interval.

## 9. Asymptotic behavior at infinity

The first solution satisfies

\[
y_1(z)=\frac1{z^2}-\frac1{z^3},
\]

and therefore

\[
\boxed{\lim_{z\to\infty}z^2y_1(z)=1.}
\]

For the second solution,

\[
y_2(z)=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
\]

Since

\[
\lim_{z\to\infty}
\frac{(z-1)\ln(z-1)}{z^2}=0,
\]

we obtain

\[
\boxed{\lim_{z\to\infty}zy_2(z)=-1.}
\]

The two solutions consequently exhibit the expected distinct leading behaviors associated with the exponents \(2\) and \(1\).

## 10. Verification and graphical investigation

The analytical derivation is supported by symbolic and high-precision numerical verification.

The following verification files are included in the project:

- `proofs/chapter5/second_solution_at_infinity.md`
- `documentation/chapter5/second_solution_symbolic_verification.md`
- `documentation/chapter5/second_solution_high_precision_verification.md`
- `scripts/chapter5/verify_second_solution_at_infinity.py`
- `scripts/chapter5/verify_second_solution_high_precision.py`

The symbolic verification uses SymPy to check the differential equation residuals and Wronskian exactly.

The high-precision numerical verification uses mpmath with 100 decimal digits of working precision, testing seven points:

\[
z\in\{1.2,1.5,2,3,5,10,20\}.
\]

The reported maximum absolute errors are:

| Quantity | Maximum absolute error |
|---|---:|
| First solution ODE residual | \(1.78591779887855\times10^{-102}\) |
| Second solution ODE residual | \(1.42873423910284\times10^{-101}\) |
| Wronskian identity | \(3.57183559775711\times10^{-102}\) |

These numerical results provide computational support for the analytical identities; they are not interval-arithmetic certificates.

The graphical investigation is implemented in:

`scripts/chapter5/plot_solutions_at_infinity.py`

The generated figures are:

- `figures/chapter5/solutions_at_infinity.png`
- `figures/chapter5/asymptotic_behavior_at_infinity.png`
- `figures/chapter5/wronskian_at_infinity.png`

They illustrate the two solutions, their asymptotic behavior, and the Wronskian identity.

## 11. Final conclusion

For the Gauss hypergeometric differential equation with parameters

\[
a=1,\qquad b=2,\qquad c=4,
\]

the Frobenius analysis at infinity gives indicial exponents \(1\) and \(2\). The larger-exponent branch yields an ordinary Frobenius solution, whereas the smaller-exponent branch encounters a resonance obstruction.

Reduction of order constructs the logarithmic second solution explicitly.

The resulting pair is

\[
\boxed{
y_1(z)=\frac{z-1}{z^3},
\qquad
y_2(z)=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
}
\]

Their Wronskian is

\[
\boxed{W_z(y_1,y_2)=-z^{-4}\ne0.}
\]

Therefore, they form a fundamental system on \(z>1\).

**Chapter 5 analytical derivation, symbolic verification, high-precision numerical verification, and graphical investigation are completed.**
