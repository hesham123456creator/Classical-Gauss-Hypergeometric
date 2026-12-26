# Pfaff's Transformations — Analytical Proof

## 1. Theorem

The classical Gauss hypergeometric function satisfies Pfaff's
first transformation:

\[
\boxed{
{}_2F_1(a,b;c;z)
=
(1-z)^{-a}
{}_2F_1\left(a,c-b;c;\frac{z}{z-1}\right).
}
\]

For the integral proof below, assume

\[
\operatorname{Re}(c)>\operatorname{Re}(b)>0,
\qquad 0\leq z<1.
\]

Under these assumptions, the Euler integral representation is
valid and the real powers appearing in the change of variables
are unambiguous.

The identity extends by analytic continuation wherever both
sides are defined, provided consistent branches are used and
\(c\notin\{0,-1,-2,\ldots\}\).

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

This representation is valid under the assumptions stated
in Section 1.

## 3. Change of Variables

Introduce the substitution

\[
s=1-t.
\]

Then

\[
t=1-s,\qquad 1-t=s,\qquad dt=-ds.
\]

The integration limits become

\[
t=0\Rightarrow s=1,
\qquad
t=1\Rightarrow s=0.
\]

Reversing the integration limits gives

\[
\begin{aligned}
{}_2F_1(a,b;c;z)
={}&
\frac{\Gamma(c)}
{\Gamma(b)\Gamma(c-b)}
\\
&\times
\int_0^1
(1-s)^{b-1}s^{c-b-1}
(1-z+zs)^{-a}\,ds.
\end{aligned}
\]

The crucial factorization is

\[
1-z+zs
=
(1-z)\left(1-\frac{z}{z-1}s\right).
\]

Therefore,

\[
(1-z+zs)^{-a}
=
(1-z)^{-a}
\left(1-\frac{z}{z-1}s\right)^{-a}.
\]

Substitution yields

\[
\begin{aligned}
{}_2F_1(a,b;c;z)
={}&
(1-z)^{-a}
\frac{\Gamma(c)}
{\Gamma(b)\Gamma(c-b)}
\\
&\times
\int_0^1
s^{c-b-1}(1-s)^{b-1}
\left(1-\frac{z}{z-1}s\right)^{-a}\,ds.
\end{aligned}
\]

## 4. Recognition of the Transformed Function

The Euler integral representation for

\[
{}_2F_1\left(a,c-b;c;\frac{z}{z-1}\right)
\]

is

\[
\begin{aligned}
&{}_2F_1\left(a,c-b;c;\frac{z}{z-1}\right)
\\
&=
\frac{\Gamma(c)}
{\Gamma(c-b)\Gamma(b)}
\int_0^1
s^{c-b-1}(1-s)^{b-1}
\left(1-\frac{z}{z-1}s\right)^{-a}\,ds.
\end{aligned}
\]

Comparing this expression with the result of Section 3,
we obtain

\[
\boxed{
{}_2F_1(a,b;c;z)
=
(1-z)^{-a}
{}_2F_1\left(a,c-b;c;\frac{z}{z-1}\right).
}
\]

This proves Pfaff's first transformation.

## 5. The Companion Transformation

The defining hypergeometric series is symmetric in its first
two parameters:

\[
{}_2F_1(a,b;c;z)={}_2F_1(b,a;c;z).
\]

For a direct application of the Euler-integral proof after
interchanging \(a\) and \(b\), we initially impose the
additional condition

\[
\operatorname{Re}(c)>\operatorname{Re}(a)>0.
\]

Applying the first Pfaff transformation after interchanging
\(a\) and \(b\), we obtain

\[
{}_2F_1(b,a;c;z)
=
(1-z)^{-b}
{}_2F_1\left(b,c-a;c;\frac{z}{z-1}\right).
\]

Using symmetry once more gives the companion identity:

\[
\boxed{
{}_2F_1(a,b;c;z)
=
(1-z)^{-b}
{}_2F_1\left(c-a,b;c;\frac{z}{z-1}\right).
}
\]

For fixed \(b,c\) satisfying the original assumptions, both
sides are entire functions of \(a\). The identity therefore
extends from the common open parameter domain
\(\operatorname{Re}(c)>\operatorname{Re}(a)>0\)
to all complex \(a\), by the identity theorem for
holomorphic functions.

## 6. Application to the Selected Parameters

Consider

\[
a=1,\qquad b=2,\qquad c=4,\qquad z=\frac12.
\]

The transformed argument is

\[
\frac{z}{z-1}
=
\frac{1/2}{1/2-1}
=-1.
\]

For the first transformation,

\[
(1-z)^{-a}=2.
\]

Hence

\[
\boxed{
{}_2F_1(1,2;4;\tfrac12)
=
2\,{}_2F_1(1,2;4;-1).
}
\]

For the companion transformation,

\[
(1-z)^{-b}=4,
\]

and consequently

\[
\boxed{
{}_2F_1(1,2;4;\tfrac12)
=
4\,{}_2F_1(3,2;4;-1).
}
\]

The original Euler integral conditions are satisfied because

\[
4>2>0.
\]

## 7. Convergence and Analytic Continuation

For the first transformed function,

\[
{}_2F_1(1,2;4;-1),
\]

the magnitude of its general power-series term is

\[
\begin{aligned}
|u_n|
&=
\frac{(1)_n(2)_n}{(4)_n n!}\\
&=
\frac{6}{(n+2)(n+3)}
=
O(n^{-2}).
\end{aligned}
\]

Consequently, the defining power series converges absolutely
at \(z=-1\).

For the companion transformed function,

\[
{}_2F_1(3,2;4;-1),
\]

the magnitude of its general power-series term is

\[
\begin{aligned}
|v_n|
&=
\frac{(3)_n(2)_n}{(4)_n n!}\\
&=
\frac{3(n+1)}{n+3}
\longrightarrow 3.
\end{aligned}
\]

Thus the general term does not tend to zero, and the defining
power series diverges at \(z=-1\).

The companion identity must therefore be evaluated using
analytic continuation, rather than the defining power series
at the transformed argument.

This distinction is important for the numerical verification.

## 8. Conclusion

Both Pfaff transformations have been derived from Euler's
integral representation.

The first follows directly from the substitution \(s=1-t\).
The second follows from the symmetry of the two upper
parameters of the Gauss hypergeometric function.

The selected numerical example will be used for independent
high-precision verification of both identities.
