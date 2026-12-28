# Chapter 7 — Singular Points and Local Exponents of the Gauss Hypergeometric Equation

## 7.1 Introduction

The Gauss hypergeometric differential equation is

\[
z(1-z)y''+[c-(a+b+1)z]y'-aby=0,
\]

where \(a,b,c\) are complex parameters.

The purpose of this chapter is to classify the possible singular points of this equation, establish their regular-singular character, calculate their local exponents, and introduce the Riemann \(P\)-symbol.

We also examine exponent differences and resonance, together with the Frobenius recurrence relations and their compatibility conditions.

The three distinguished points are

\[
z=0,\qquad z=1,\qquad z=\infty.
\]

The detailed construction of resonant solutions at finite singular points is developed separately in

`frobenius_resonance_finite_singularities.md`.

The present chapter provides the general classification and local-exponent framework needed for the subsequent study of Frobenius solutions and connection formulas.

---

## 7.2 Normalized equation and possible singular points

For \(z\neq 0,1\), divide the differential equation by \(z(1-z)\). We obtain

\[
y''+P(z)y'+Q(z)y=0,
\]

where

\[
P(z)=\frac{c-(a+b+1)z}{z(1-z)}
\]

and

\[
Q(z)=-\frac{ab}{z(1-z)}.
\]

The denominators show that the only possible finite singular points are

\[
z=0,\qquad z=1.
\]

The point at infinity must also be examined. We will do so by introducing the reciprocal coordinate

\[
w=\frac{1}{z}.
\]

Thus, the equation has at most three singular points on the extended complex plane:

\[
\boxed{0,\quad 1,\quad \infty.}
\]

For exceptional parameter values, a possible singular point may become ordinary because of cancellation in the normalized coefficients. In generic parameter settings, all three points are genuine singular points.

---

## 7.3 Classification of the singular points

### 7.3.1 Regular singularity at \(z=0\)

For a normalized second-order equation

\[
y''+P(z)y'+Q(z)y=0,
\]

a finite point \(z_0\) is regular singular if

\[
(z-z_0)P(z)
\quad\text{and}\quad
(z-z_0)^2Q(z)
\]

are analytic at \(z_0\).

At \(z=0\), we have

\[
zP(z)=
\frac{c-(a+b+1)z}{1-z},
\]

which is analytic at \(z=0\), and

\[
z^2Q(z)=
-\frac{abz}{1-z},
\]

which is also analytic at \(z=0\).

Therefore, \(z=0\) is a regular singular point whenever it is singular.

### 7.3.2 Regular singularity at \(z=1\)

At \(z=1\),

\[
(z-1)P(z)
=
-\frac{c-(a+b+1)z}{z},
\]

which is analytic at \(z=1\), and

\[
(z-1)^2Q(z)
=
\frac{ab(z-1)}{z},
\]

which is also analytic at \(z=1\).

Consequently, \(z=1\) is a regular singular point whenever it is singular.

### 7.3.3 Regular singularity at infinity

Introduce

\[
w=\frac{1}{z},
\qquad
Y(w)=y\left(\frac{1}{w}\right).
\]

The derivatives are

\[
y'(z)=-w^2Y'(w),
\]

and

\[
y''(z)=w^4Y''(w)+2w^3Y'(w).
\]

Substitution into the Gauss equation gives

\[
w^2(w-1)Y''
+w[(a+b-1)+(2-c)w]Y'
-abY=0.
\]

For \(w\neq 0,1\), divide by \(w^2(w-1)\):

\[
Y''+\widetilde P(w)Y'
+\widetilde Q(w)Y=0,
\]

where

\[
\widetilde P(w)
=
\frac{(a+b-1)+(2-c)w}{w(w-1)}
\]

and

\[
\widetilde Q(w)
=
-\frac{ab}{w^2(w-1)}.
\]

At \(w=0\),

\[
w\widetilde P(w)
=
\frac{(a+b-1)+(2-c)w}{w-1},
\]

and

\[
w^2\widetilde Q(w)
=
-\frac{ab}{w-1}.
\]

Both expressions are analytic at \(w=0\). Hence \(w=0\), corresponding to \(z=\infty\), is a regular singular point whenever it is singular.

### 7.3.4 Fuchsian character

All possible singular points of the Gauss equation are regular singular points. Therefore, the Gauss hypergeometric equation is a Fuchsian differential equation on the Riemann sphere.

For generic parameters, its three singular points are precisely

\[
\boxed{z=0,\quad z=1,\quad z=\infty.}
\]

---

## 7.4 Local exponents and indicial equations

We now calculate the local exponents at the three singular points.

### 7.4.1 Exponents at \(z=0\)

Consider a Frobenius expansion

\[
y(z)=\sum_{n=0}^{\infty}A_nz^{n+r},
\qquad A_0\neq 0.
\]

The lowest-power terms in the differential equation yield

\[
r(r-1)+cr=0.
\]

Thus, the indicial equation is

\[
r(r+c-1)=0.
\]

Its roots are

\[
\boxed{r_1=0,\qquad r_2=1-c.}
\]

These are the local exponents at \(z=0\).

### 7.4.2 Exponents at \(z=1\)

Set

\[
x=1-z,\qquad u(x)=y(1-x).
\]

Since

\[
y'(z)=-u'(x),\qquad y''(z)=u''(x),
\]

the Gauss equation becomes

\[
x(1-x)u''
+[a+b+1-c-(a+b+1)x]u'
-abu=0.
\]

Assume a Frobenius expansion

\[
u(x)=\sum_{n=0}^{\infty}B_nx^{n+r},
\qquad B_0\neq 0.
\]

The lowest-power terms give

\[
r(r-1)+(a+b+1-c)r=0.
\]

Therefore, the indicial equation is

\[
r(r+a+b-c)=0.
\]

The roots are

\[
\boxed{r_1=0,\qquad r_2=c-a-b.}
\]

These are the local exponents at \(z=1\).

### 7.4.3 Exponents at infinity

Use the reciprocal coordinate \(w=1/z\). The transformed equation is

\[
w^2(w-1)Y''
+w[(a+b-1)+(2-c)w]Y'
-abY=0.
\]

Assume

\[
Y(w)=\sum_{n=0}^{\infty}C_nw^{n+r},
\qquad C_0\neq 0.
\]

The lowest-power terms give

\[
-r(r-1)+(a+b-1)r-ab=0.
\]

Equivalently,

\[
(r-a)(r-b)=0.
\]

Hence the local exponents in the coordinate \(w=1/z\) are

\[
\boxed{r_1=a,\qquad r_2=b.}
\]

In terms of the original variable \(z\), the corresponding leading behaviors are

\[
z^{-a},\qquad z^{-b}.
\]

### 7.4.4 Summary of local exponents

| Singular point | Local coordinate | Indicial equation | Exponents |
|---|---|---|---|
| \(z=0\) | \(z\) | \(r(r+c-1)=0\) | \(0,\ 1-c\) |
| \(z=1\) | \(x=1-z\) | \(r(r+a+b-c)=0\) | \(0,\ c-a-b\) |
| \(z=\infty\) | \(w=1/z\) | \((r-a)(r-b)=0\) | \(a,\ b\) |

At infinity, the exponents refer to powers of \(w=1/z\), not powers of \(z\).

---

## 7.5 Riemann \(P\)-symbol and Fuchs relation

### 7.5.1 Riemann \(P\)-symbol

The local exponents can be summarized using the Riemann \(P\)-symbol:

\[
P\left\{
\begin{matrix}
0&1&\infty\\
0&0&a\\
1-c&c-a-b&b
\end{matrix};z
\right\}.
\]

The columns correspond to the singular points, and the two entries in each column are the corresponding local exponents.

At infinity, the entries \(a\) and \(b\) refer to the local coordinate \(w=1/z\). They correspond to behaviors \(z^{-a}\) and \(z^{-b}\).

The \(P\)-symbol records the singular points and their local exponents. It does not, by itself, determine the complete local solutions, logarithmic coefficients, or global connection constants.

### 7.5.2 Fuchs relation

For a second-order Fuchsian equation with three singular points on the Riemann sphere, the sum of all six local exponents is equal to one.

For the Gauss equation, this sum is

\[
S=(0+1-c)+(0+c-a-b)+(a+b).
\]

Simplifying,

\[
S=1-c+c-a-b+a+b=1.
\]

Thus,

\[
\boxed{S=1.}
\]

This verifies the Fuchs relation for the Gauss hypergeometric equation.

---

## 7.6 Exponent differences and resonance

The differences between the two local exponents are

\[
\delta_0=1-c,
\]

\[
\delta_1=c-a-b,
\]

and

\[
\delta_\infty=a-b.
\]

A singular point is called resonant when the difference between its two local exponents is an integer.

Consequently:

- At \(z=0\), resonance occurs when \(c\in\mathbb Z\).
- At \(z=1\), resonance occurs when \(c-a-b\in\mathbb Z\).
- At \(z=\infty\), resonance occurs when \(a-b\in\mathbb Z\).

The repeated-exponent cases are:

\[
\begin{aligned}
z=0 &: \quad c=1,\\
z=1 &: \quad c=a+b,\\
z=\infty &: \quad a=b.
\end{aligned}
\]

### 7.6.1 Nonresonant case

If the exponent difference is not an integer, the two exponents are nonresonant. Under the usual admissibility conditions for the hypergeometric series, two independent local Frobenius solutions can be constructed.

### 7.6.2 Resonant case

If the exponent difference is an integer, resonance occurs. However, resonance does not automatically imply the presence of a logarithm.

The Frobenius recurrence relation must be examined at the critical index. If the recurrence becomes incompatible, a logarithmic contribution is required in constructing the second independent solution.

If the compatibility condition is satisfied, a log-free Frobenius solution may be possible. The subsequent recurrence and the construction of a second independent solution must still be checked.

For repeated exponents, the second independent local solution in the usual second-order regular-singular setting contains a logarithmic contribution.

A detailed treatment of resonance and logarithmic solutions at finite singular points is given in

`frobenius_resonance_finite_singularities.md`.

---

## 7.7 Frobenius recurrence relations and compatibility conditions

The indicial equation determines the possible leading exponents. The recurrence relation determines the subsequent coefficients and reveals whether a Frobenius series can be continued through a resonant index.

### 7.7.1 Recurrence at \(z=0\)

Substitution of

\[
y(z)=\sum_{n=0}^{\infty}A_nz^{n+r}
\]

into the Gauss equation gives

\[
(n+r)(n+r+c-1)A_n
=
(n+r+a-1)(n+r+b-1)A_{n-1},
\]

for \(n\geq 1\).

For a nonzero integer exponent difference, let

\[
m=|1-c|,
\qquad
r=\min(0,1-c).
\]

At the critical index \(n=m\), the coefficient multiplying \(A_m\) vanishes. The compatibility condition becomes

\[
0\cdot A_m
=
(m+r+a-1)(m+r+b-1)A_{m-1}.
\]

Thus, compatibility requires

\[
\boxed{
(m+r+a-1)(m+r+b-1)A_{m-1}=0.
}
\]

### 7.7.2 Recurrence at \(z=1\)

Using \(x=1-z\), write

\[
u(x)=\sum_{n=0}^{\infty}B_nx^{n+r}.
\]

The recurrence relation is

\[
(n+r)(n+r+a+b-c)B_n
=
(n+r+a-1)(n+r+b-1)B_{n-1},
\]

for \(n\geq 1\).

For a nonzero integer exponent difference, let

\[
m=|c-a-b|,
\qquad
r=\min(0,c-a-b).
\]

At \(n=m\), the coefficient multiplying \(B_m\) vanishes. The compatibility condition is

\[
\boxed{
(m+r+a-1)(m+r+b-1)B_{m-1}=0.
}
\]

### 7.7.3 Recurrence at infinity

In the coordinate \(w=1/z\), write

\[
Y(w)=\sum_{n=0}^{\infty}C_nw^{n+r}.
\]

The recurrence relation is

\[
(n+r-a)(n+r-b)C_n
=
(n+r-1)(n+r-c)C_{n-1},
\]

for \(n\geq 1\).

For a nonzero integer exponent difference, let

\[
m=|a-b|,
\qquad
r=\min(a,b),
\]

where the minimum is understood by real part; when \(a-b\) is an integer, \(a\) and \(b\) have the same imaginary part.

At the critical index \(n=m\), the coefficient multiplying \(C_m\) vanishes. The compatibility condition becomes

\[
\boxed{
(m+r-1)(m+r-c)C_{m-1}=0.
}
\]

### 7.7.4 Interpretation of compatibility

The compatibility conditions above are necessary tests for continuing the smaller-exponent Frobenius series through the critical index.

They must be interpreted without dividing by a coefficient that vanishes at that index. If an earlier recurrence coefficient causes a series to terminate, the corresponding coefficient may already be zero, and compatibility must be assessed using the full recurrence.

A nonzero right-hand side at the critical index prevents continuation of that pure Frobenius series in the proposed form. In that case, a logarithmic contribution is needed to construct the second independent local solution.

If the compatibility condition is satisfied, the recurrence can pass the critical index, subject to checking all subsequent indices. This does not by itself establish the complete form of the second independent solution.

The repeated-exponent cases, for which \(m=0\), require the repeated-root version of Frobenius theory rather than the nonzero critical-index formulas above.

---

## 7.8 Detailed study of resonance at finite singularities

The general classification and compatibility framework in this chapter is complemented by the separate document

`frobenius_resonance_finite_singularities.md`.

That document develops the detailed analysis of Frobenius resonance at the finite singular points \(z=0\) and \(z=1\), including the relevant recurrence and compatibility issues.

The two documents should be read together:

- The present chapter establishes the singularity classification, local exponents, exponent differences, and general recurrence framework.
- The separate resonance document develops the detailed finite-singularity analysis without duplicating it here.

---

## 7.9 Exceptional parameter values and terminating solutions

The standard Gauss hypergeometric power series is

\[
{}_2F_1(a,b;c;z)
=
\sum_{n=0}^{\infty}
\frac{(a)_n(b)_n}{(c)_n\,n!}z^n,
\]

where

\[
c\notin\{0,-1,-2,\ldots\}.
\]

If either \(a\) or \(b\) is a nonpositive integer, the series terminates and represents a polynomial, provided the denominator parameter is admissible.

Such terminating solutions are important in the study of exceptional parameter values and may affect the recurrence compatibility conditions.

However, the existence of one polynomial solution does not automatically imply that the second independent solution is log-free. The second solution must be examined separately.

A complete classification of termination and compatibility in the
resonant cases at \(z=0\) and \(z=1\), including the conditions
under which both properties hold simultaneously, is given in
Section 7.8.8 of
`frobenius_resonance_finite_singularities.md`.

The differential equation itself may still be considered for parameter values at which the defining hypergeometric series is not admissible. The restriction on \(c\) stated above concerns the standard defining series, not the existence of the differential equation as a formal differential equation.

---

## 7.10 Conclusions

In this chapter, we have established the singularity structure of the Gauss hypergeometric differential equation.

The main results are:

1. The only possible singular points on the extended complex plane are \(z=0\), \(z=1\), and \(z=\infty\).
2. Each of these points is regular singular whenever it is singular.
3. The local exponent pairs are
   \[
   (0,1-c),\qquad
   (0,c-a-b),\qquad
   (a,b).
   \]
4. The Riemann \(P\)-symbol summarizes the local exponent data.
5. The sum of all six exponents satisfies the Fuchs relation.
6. Resonance occurs when one of the three exponent differences is an integer.
7. The Frobenius recurrence relations provide the compatibility tests needed to investigate resonant solutions.

These results provide the foundation for the subsequent study of local Frobenius solutions, connection formulas, and analytic continuation of the Gauss hypergeometric function.

---

## References and internal cross-references

- Chapter 5: Frobenius solutions at infinity.
- Chapter 6: Derivation of the Gauss hypergeometric differential equation.
- `frobenius_resonance_finite_singularities.md`: Detailed treatment of resonance at the finite singular points.
- Chapter 8: Frobenius solutions at zero and one.
- Chapter 9: Connection formulas.
