# Derivation of Gauss's Hypergeometric Differential Equation

## 1. Objective

We derive Gauss's hypergeometric differential equation directly from the defining power series of the classical hypergeometric function.

The objective is to establish the equation without assuming it in advance.

## 2. Definition of the Hypergeometric Function

The Gauss hypergeometric function is defined by

\[
y(z)={}_2F_1(a,b;c;z)
=\sum_{n=0}^{\infty} A_n z^n,
\]

where

\[
A_n=\frac{(a)_n(b)_n}{(c)_n n!},
\]

and \(c\notin\{0,-1,-2,\ldots\}\).

Here, the Pochhammer symbol is defined by

\[
(a)_n=a(a+1)\cdots(a+n-1),\qquad (a)_0=1.
\]

The power series converges for \(|z|<1\), with possible additional convergence at boundary points.

## 3. Derivation of the Coefficient Recurrence

From the definition of the Pochhammer symbol,

\[
(a)_{n+1}=(a+n)(a)_n.
\]

Similarly,

\[
(b)_{n+1}=(b+n)(b)_n,
\]

and

\[
(c)_{n+1}=(c+n)(c)_n.
\]

Since \(c\) is not a nonpositive integer, \(c+n\neq 0\)
for every nonnegative integer \(n\). Thus the coefficient ratio
is well-defined, and

\[
A_{n+1}
=\frac{(a+n)(b+n)}{(c+n)(n+1)}A_n.
\]

Consequently, the coefficients satisfy

\[
\boxed{
(n+1)(n+c)A_{n+1}
=(n+a)(n+b)A_n.
}
\tag{1}
\]

This recurrence is the key to deriving the differential equation.

## 4. Termwise Differentiation

Inside the disk of convergence \(|z|<1\), the power series can be differentiated term by term.

The first derivative is

\[
y'(z)=\sum_{n=1}^{\infty}nA_nz^{n-1}.
\]

After shifting the index,

\[
y'(z)=\sum_{n=0}^{\infty}(n+1)A_{n+1}z^n.
\]

The second derivative is

\[
y''(z)=\sum_{n=2}^{\infty}n(n-1)A_nz^{n-2}.
\]

After shifting the index,

\[
y''(z)=\sum_{n=0}^{\infty}
(n+2)(n+1)A_{n+2}z^n.
\]

## 5. Construction of the Differential Equation

Consider the expression

\[
L[y]=z(1-z)y''
+[c-(a+b+1)z]y'-aby.
\]

We calculate the coefficient of \(z^n\) in each term.

First,

\[
zy''=\sum_{n=0}^{\infty}
(n+1)nA_{n+1}z^n,
\]

and

\[
-z^2y''=-\sum_{n=0}^{\infty}
n(n-1)A_nz^n.
\]

Also,

\[
cy'=c\sum_{n=0}^{\infty}
(n+1)A_{n+1}z^n,
\]

\[
-(a+b+1)zy'
=-(a+b+1)\sum_{n=0}^{\infty}
nA_nz^n,
\]

and

\[
-aby=-ab\sum_{n=0}^{\infty}A_nz^n.
\]

Combining these expressions, the coefficient of \(z^n\) in \(L[y]\) is

\[
\begin{aligned}
C_n={}&(n+1)nA_{n+1}
+c(n+1)A_{n+1}\\
&-n(n-1)A_n\\
&-(a+b+1)nA_n-abA_n.
\end{aligned}
\]

Collecting terms gives

\[
\begin{aligned}
C_n={}&(n+1)(n+c)A_{n+1}\\
&-\left[n(n-1)+(a+b+1)n+ab\right]A_n.
\end{aligned}
\]

Observe that

\[
\begin{aligned}
&n(n-1)+(a+b+1)n+ab\\
&=n^2+(a+b)n+ab\\
&=(n+a)(n+b).
\end{aligned}
\]

Hence,

\[
C_n=(n+1)(n+c)A_{n+1}
-(n+a)(n+b)A_n.
\]

By the coefficient recurrence (1),

\[
C_n=0
\]

for every nonnegative integer \(n\).

Thus every coefficient in the power series expansion of \(L[y]\) vanishes.

We conclude that

\[
L[y]=0.
\]

## 6. Main Result

Therefore, the Gauss hypergeometric function satisfies the differential equation

\[
\boxed{
z(1-z)y''(z)
+[c-(a+b+1)z]y'(z)
-aby(z)=0.
}
\]

This is Gauss's hypergeometric differential equation.

## 7. Conditions and Domain of Validity

The derivation assumes:

1. \(a,b\) are arbitrary complex parameters.
2. \(c\notin\{0,-1,-2,\ldots\}\), so the defining coefficients are well-defined.
3. The power series is considered in its disk of convergence \(|z|<1\).
4. Termwise differentiation is valid inside that disk.

The differential equation has regular singular points at

\[
z=0,\qquad z=1,\qquad z=\infty.
\]

The power-series argument above establishes the differential
equation in the disk \(|z|<1\).

Solutions can be analytically continued along paths avoiding the
singular points. This extends their study beyond the original disk
of convergence, with appropriate branch choices.

## 8. Conclusion

Starting from the defining power series of the Gauss hypergeometric function, we derived the coefficient recurrence and used termwise differentiation to establish Gauss's hypergeometric differential equation.

The proof is analytical and does not rely on numerical approximation.

Numerical verification, graphical investigation, and further applications will be developed in subsequent stages.
