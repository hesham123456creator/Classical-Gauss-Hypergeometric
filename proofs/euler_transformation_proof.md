# Euler's Transformation — Analytical Proof

## 1. Theorem

The classical Gauss hypergeometric function satisfies Euler's
transformation:

\[
\boxed{
{}_2F_1(a,b;c;z)
=
(1-z)^{c-a-b}
{}_2F_1(c-a,c-b;c;z)
}
\]

For the integral proof below, assume

\[
\operatorname{Re}(c)>\operatorname{Re}(b)>0,
\qquad 0\leq z<1.
\]

The identity also extends to the usual analytic domain
\(|z|<1\), with the appropriate branch convention.

## 2. Euler's Integral Representation

Recall that

\[
{}_2F_1(a,b;c;z)
=
\frac{\Gamma(c)}
{\Gamma(b)\Gamma(c-b)}
\int_0^1
t^{b-1}(1-t)^{c-b-1}
(1-zt)^{-a}\,dt.
\]

This representation is valid under the conditions stated above.

## 3. Integral Representation of the Transformed Function

Applying Euler's integral representation to the
transformed hypergeometric function gives

\[
\begin{aligned}
&{}_2F_1(c-a,c-b;c;z)\\
&=
\frac{\Gamma(c)}
{\Gamma(c-b)\Gamma(b)}
\int_0^1
t^{c-b-1}(1-t)^{b-1}
(1-zt)^{a-c}\,dt.
\end{aligned}
\]

Multiplying by the prefactor,

\[
\begin{aligned}
&(1-z)^{c-a-b}
{}_2F_1(c-a,c-b;c;z)\\
&=
\frac{\Gamma(c)}
{\Gamma(c-b)\Gamma(b)}
(1-z)^{c-a-b}\\
&\quad\times
\int_0^1
t^{c-b-1}(1-t)^{b-1}
(1-zt)^{a-c}\,dt.
\end{aligned}
\]

## 4. Change of Variables

Introduce the substitution

\[
u=\frac{1-t}{1-zt}.
\]

Solving for \(t\), we obtain

\[
t=\frac{1-u}{1-zu}.
\]

Furthermore,

\[
1-t=\frac{u(1-z)}{1-zu},
\]

\[
1-zt=\frac{1-z}{1-zu},
\]

and

\[
dt=-\frac{1-z}{(1-zu)^2}\,du.
\]

The integration limits transform as follows:

\[
t=0\Rightarrow u=1,
\qquad
t=1\Rightarrow u=0.
\]

Substituting these expressions into the integral and
reversing the integration limits gives

\[
\begin{aligned}
&\int_0^1
t^{c-b-1}(1-t)^{b-1}
(1-zt)^{a-c}\,dt\\
&=(1-z)^{a+b-c}
\int_0^1
u^{b-1}(1-u)^{c-b-1}
(1-zu)^{-a}\,du.
\end{aligned}
\]

## 5. Completion of the Proof

Consequently,

\[
\begin{aligned}
&(1-z)^{c-a-b}
{}_2F_1(c-a,c-b;c;z)\\
&=
\frac{\Gamma(c)}
{\Gamma(b)\Gamma(c-b)}
\int_0^1
u^{b-1}(1-u)^{c-b-1}
(1-zu)^{-a}\,du.
\end{aligned}
\]

By Euler's integral representation, the right-hand
side is precisely

\[
{}_2F_1(a,b;c;z).
\]

Therefore,

\[
\boxed{
{}_2F_1(a,b;c;z)
=
(1-z)^{c-a-b}
{}_2F_1(c-a,c-b;c;z)
}
\]

The theorem is proved.

---

## 6. Application to the Selected Parameters

Consider

\[
a=1,\qquad b=2,\qquad c=4,\qquad z=\frac12.
\]

The exponent is

\[
c-a-b=4-1-2=1.
\]

Also,

\[
c-a=3,\qquad c-b=2.
\]

Thus Euler's transformation becomes

\[
\boxed{
{}_2F_1(1,2;4;\tfrac12)
=
\frac12{}_2F_1(3,2;4;\tfrac12)
}
\]

The integral conditions are satisfied because

\[
4>2>0.
\]

## 7. Numerical Verification

The identity was independently evaluated using
the defining hypergeometric power series in Python
with `mpmath` at 80 decimal digits.

The results were:

\[
\begin{aligned}
LHS={}&1.3644676665613125739864290850\ldots\\
RHS={}&1.3644676665613125739864290850\ldots
\end{aligned}
\]

The computed absolute residual was

\[
\boxed{
|LHS-RHS|
=
1.26506375318766\times10^{-80}
}
\]

The independent series verification returned PASS.

A separate graph was generated over

\[
0\leq z\leq0.9.
\]

It compares both expressions and plots their absolute
numerical difference.

**Note:** The residual is a finite-precision numerical
quantity, not an exact mathematical error bound.

## 8. Conclusion

Euler's transformation has been established analytically
using Euler's integral representation and a change of
variables.

Its specialization to the selected parameters has
also been independently verified numerically.

The analytical proof and numerical experiment agree.

**Status: ANALYTICAL PROOF COMPLETED.**
