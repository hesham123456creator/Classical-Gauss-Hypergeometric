# Chapter 5 — Frobenius Analysis at Infinity

## 1. Objective

We investigate the local solutions of the classical Gauss hypergeometric differential equation near its singular point \(z=\infty\).

The starting equation is

\[
z(1-z)y''+[c-(a+b+1)z]y'-aby=0.
\]

We introduce the reciprocal variable

\[
w=\frac1z,\qquad Y(w)=y(1/w).
\]

The point \(z=\infty\) is transformed into \(w=0\).

---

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

Substituting these expressions into the original equation and simplifying gives

\[
\boxed{
w^2(w-1)Y''
+w[(a+b-1)+(2-c)w]Y'
-abY=0.
}
\]

Thus, \(w=0\) is a regular singular point.

---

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

---

## 4. Frobenius recurrence relation

Collecting the coefficients of \(w^{n+r-1}\), for \(n\geq1\), gives

\[
\boxed{
(n+r-a)(n+r-b)A_n
=(n+r-1)(n+r-c)A_{n-1}.
}
\]

This recurrence will be used to investigate the two local solution branches.

---

## 5. Application to the parameters \(a=1,\ b=2,\ c=4\)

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

### 5.1 The branch \(r=2\)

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
Y_2(w)=w^2-w^3.
\]

Returning to the original variable,

\[
\boxed{
y_2(z)=\frac{z-1}{z^3}.
}
\]

This is an exact solution of the original differential equation.

### 5.2 The branch \(r=1\)

The recurrence becomes

\[
n(n-1)A_n=n(n-3)A_{n-1}.
\]

At \(n=1\),

\[
0=-2A_0.
\]

This contradicts the Frobenius condition \(A_0\ne0\).

Therefore, an ordinary Frobenius power series corresponding to \(r=1\) does not exist.

A logarithmic solution must be investigated.

---

## 6. Preliminary conclusion

For \(a=1,\ b=2,\ c=4\), the local analysis at infinity establishes:

1. The point \(z=\infty\) is a regular singular point.
2. Its exponents in \(w=1/z\) are \(1\) and \(2\).
3. One exact local solution is

\[
\boxed{y_2(z)=\frac{z-1}{z^3}.}
\]

4. The second Frobenius branch encounters a resonance obstruction and requires further investigation.

**Important:** The logarithmic structure and the complete second local solution have not yet been established. They will be derived independently in the next stage.

---

## 7. Research status

- Transformation to the reciprocal variable: derived.
- Transformed differential equation: derived.
- Indicial equation: derived.
- General recurrence relation: derived.
- First local solution for the selected parameters: established.
- Second local solution: pending.
- Numerical verification: pending.
- Graphical investigation: pending.
