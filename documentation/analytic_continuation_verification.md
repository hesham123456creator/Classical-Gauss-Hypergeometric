# Chapter 4 — Analytic Continuation and Local Behavior near \(z=1\)

## 1. Objective

This chapter studies the behavior of the classical Gauss hypergeometric function

\[
F(z)={}_2F_1(1,2;4;z)
\]

near the regular singular point \(z=1\).

We derive an exact representation, examine the local Frobenius structure, establish the finite limiting value, and investigate the singular behavior of the derivative.

The analysis is supported by high-precision numerical verification and graphical illustrations.

---

## 2. Differential equation

The Gauss hypergeometric differential equation is

\[
z(1-z)y''+[c-(a+b+1)z]y'-aby=0.
\]

For \(a=1,\ b=2,\ c=4\), this becomes

\[
\boxed{z(1-z)y''+4(1-z)y'-2y=0.}
\]

To study the behavior near \(z=1\), introduce

\[
x=1-z,\qquad y(z)=u(x).
\]

Since

\[
\frac{dy}{dz}=-u'(x),\qquad
\frac{d^2y}{dz^2}=u''(x),
\]

the differential equation becomes

\[
\boxed{x(1-x)u''-4xu'-2u=0.}
\]

---

## 3. Frobenius analysis near \(z=1\)

Assume a Frobenius solution

\[
u(x)=\sum_{n=0}^{\infty}A_nx^{n+r},
\qquad A_0\ne0.
\]

Substitution into the differential equation gives the indicial equation

\[
r(r-1)=0.
\]

Thus the indicial roots are

\[
\boxed{r_1=0,\qquad r_2=1.}
\]

Their difference is an integer, so the local solutions exhibit resonance.

The recurrence relation is

\[
(n+r)(n+r-1)A_n
=(n+r)(n+r+1)A_{n-1}.
\]

### 3.1 Solution corresponding to \(r=1\)

For \(r=1\),

\[
A_n=\frac{n+2}{n}A_{n-1}.
\]

Taking \(A_0=1\), we obtain

\[
A_n=\frac{(n+1)(n+2)}{2}.
\]

Consequently,

\[
u_2(x)=\sum_{n=0}^{\infty}
\frac{(n+1)(n+2)}{2}x^{n+1}
=\frac{x}{(1-x)^3}.
\]

Returning to \(z\),

\[
\boxed{y_2(z)=\frac{1-z}{z^3}.}
\]

### 3.2 Resonance and the logarithmic solution

For \(r=0\), the recurrence at \(n=1\) gives

\[
0=2A_0,
\]

which contradicts \(A_0\ne0\).

Therefore, an ordinary Frobenius power series for the second solution does not exist. A logarithmic term is required.

The local structure is consequently of the form

\[
u_1(x)=v(x)+C\phi(x)\ln x,
\]

where

\[
\phi(x)=\frac{x}{(1-x)^3}.
\]

---

## 4. Exact representation using Euler's integral

Euler's integral representation gives

\[
{}_2F_1(1,2;4;z)
=6\int_0^1\frac{t(1-t)}{1-zt}\,dt.
\]

Set \(z=1-x\), and then substitute \(s=1-t\). We obtain

\[
F(1-x)=6\int_0^1
\frac{s(1-s)}{x+(1-x)s}\,ds.
\]

Evaluating the integral yields

\[
\boxed{
F(1-x)=
\frac{3(1+x)}{(1-x)^2}
+\frac{6x\ln x}{(1-x)^3}.
}
\]

Equivalently,

\[
\boxed{
{}_2F_1(1,2;4;z)
=
\frac{3(2-z)}{z^2}
+\frac{6(1-z)}{z^3}\ln(1-z),
\quad 0<z<1.
}
\]

This is the exact expression used in the numerical verification.

### Principal branch and analytic continuation

For complex \(z\), interpret the logarithm as the principal logarithm
\(\Log(1-z)\). The expression

\[
F(z)=
\frac{3(2-z)}{z^2}
+\frac{6(1-z)}{z^3}\Log(1-z)
\]

is the analytic continuation of \({}_2F_1(1,2;4;z)\) to the cut plane

\[
\mathbb C\setminus[1,\infty).
\]

The apparent singularity at \(z=0\) is removable, and the continued
function satisfies \(F(0)=1\). The point \(z=1\) is a branch point:
although \(F(z)\to3\) as \(z\to1^{-}\), its derivative has a
logarithmic singularity there.


---

## 5. Local expansion near \(z=1\)

Using the power series

\[
\frac{1}{(1-x)^2}
=\sum_{n=0}^{\infty}(n+1)x^n
\]

and

\[
\frac{1}{(1-x)^3}
=\sum_{n=0}^{\infty}
\frac{(n+1)(n+2)}{2}x^n,
\]

we obtain

\[
F(1-x)
=
3\sum_{n=0}^{\infty}(2n+1)x^n
+
3\ln x\sum_{n=0}^{\infty}
(n+1)(n+2)x^{n+1}.
\]

In particular,

\[
\begin{aligned}
F(1-x)
={}&3+9x+15x^2+21x^3+\cdots\\
&+6x\ln x(1+3x+6x^2+10x^3+\cdots).
\end{aligned}
\]

The logarithmic term tends to zero as \(x\to0^+\).

Therefore,

\[
\boxed{
\lim_{z\to1^-}{}_2F_1(1,2;4;z)=3.
}
\]

This also agrees with Gauss's summation formula:

\[
{}_2F_1(1,2;4;1)
=
\frac{\Gamma(4)\Gamma(1)}
{\Gamma(3)\Gamma(2)}
=3.
\]

---

## 6. Derivative behavior near \(z=1\)

Differentiating the exact representation gives

\[
\boxed{
F'(1-x)=
-\frac{3(3+x)}{(1-x)^3}
-\frac{6[(1+2x)\ln x+1-x]}{(1-x)^4}.
}
\]

As \(x\to0^+\), the leading expansion is

\[
\boxed{
F'(1-x)
=
-6\ln x-15-36x\ln x-48x
+O(x^2|\ln x|).
}
\]

Since \(\ln x\to-\infty\),

\[
\boxed{
\lim_{z\to1^-}F'(z)=+\infty.
}
\]

Thus the function has a finite limit at \(z=1\), while its first derivative is unbounded there.

### 6.1 Sharper derivative asymptotic limit

The expansion implies

\[
\boxed{
\frac{F'(1-x)+6\ln x+15}{x\ln x}
=
-36-\frac{48}{\ln x}+O(x).
}
\]

Consequently,

\[
\boxed{
\frac{F'(1-x)+6\ln x+15}{x\ln x}
+\frac{48}{\ln x}
=-36+O(x).
}
\]

Hence the corrected limit is

\[
\boxed{
\lim_{x\to0^+}
\left[
\frac{F'(1-x)+6\ln x+15}{x\ln x}
+\frac{48}{\ln x}
\right]=-36.
}
\]

This corrected expression is used in the second asymptotic graph.

---

## 7. High-precision numerical verification

The analytical results were checked using Python and `mpmath` at 100 decimal digits of working precision.

### 7.1 Exact representation

The numerical values of

\[
{}_2F_1(1,2;4;z)
\]

were compared with the derived elementary expression for values approaching \(z=1\).

All tested points passed the verification tolerance of \(10^{-80}\).

Reported maximum absolute error:

\[
2.8574685\times10^{-101}.
\]

Reported maximum relative error:

\[
1.3114016\times10^{-101}.
\]

### 7.2 Differential equation residual

The exact expression was substituted into

\[
R(z)=z(1-z)y''+4(1-z)y'-2y.
\]

Ten test points were used, including points very close to \(z=1\).

All tests passed with tolerance \(10^{-70}\).

Maximum absolute residual:

\[
2.47456770213\times10^{-98}.
\]

### 7.3 Derivative singularity

High-precision calculations confirmed that the derivative increases without bound as \(x\to0^+\).

The leading approximation

\[
F'(1-x)\sim-6\ln x-15
\]

was also checked.

### 7.4 Corrected asymptotic limit

The corrected ratio

\[
\frac{F'(1-x)+6\ln x+15}{x\ln x}
+\frac{48}{\ln x}
\]

was evaluated using the exact derivative formula.

The computed values approach \(-36\). At \(x=10^{-30}\), the distance from the predicted limit was approximately

\[
1.07\times10^{-28}.
\]

All numerical observations are consistent with the analytical asymptotic expansion.

---

## 8. Graphical illustrations

### Figure 1 — Analytic continuation and local behavior

File:

`figures/analytic_continuation_behavior.png`

This figure illustrates the behavior of the hypergeometric function near \(z=1\), including its finite limiting value \(3\) and the divergence of its derivative.

### Figure 2 — Sharp derivative asymptotic limit

File:

`figures/derivative_asymptotic_limit.png`

This figure illustrates the convergence of the corrected derivative ratio toward \(-36\).

The graphs provide visual confirmation of the numerical behavior; they do not replace the analytical derivations.

---

## 9. Conclusion

For the classical Gauss hypergeometric function

\[
F(z)={}_2F_1(1,2;4;z),
\]

we have established the following results:

1. The point \(z=1\) is a regular singular point.
2. The indicial roots are \(0\) and \(1\), with an integer difference.
3. The local solution structure requires a logarithmic term.
4. An exact elementary representation has been derived.
5. The function has the finite limiting value \(3\) as \(z\to1^-\).
6. Its first derivative diverges to \(+\infty\).
7. The corrected derivative asymptotic ratio converges to \(-36\).
8. High-precision numerical tests support the analytical results.

These results complete the analytical and numerical investigation of the local behavior near \(z=1\).

---

**Project:** Classical Gauss Hypergeometric Function

**Chapter:** 4 — Analytic Continuation and Local Behavior near \(z=1\)

**Numerical precision:** 100 decimal digits

**Status:** Analytical derivations, high-precision numerical verification, and documentation completed; Git integration pending.
