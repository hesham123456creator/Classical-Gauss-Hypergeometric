# Chapter 8 — Frobenius Solutions at Zero and One

## 1. Introduction and Governing Differential Equation

### 1.1 The Gauss hypergeometric equation

The Gauss hypergeometric differential equation is

\[
z(1-z)y''(z)+[c-(a+b+1)z]y'(z)-aby(z)=0.
\]

Its three regular singular points are \(z=0\), \(z=1\), and
\(z=\infty\). The Frobenius method provides local series solutions
near each regular singular point.

This chapter focuses on the construction of local solutions at
\(z=0\) and \(z=1\), with particular attention to the role of
resonance and the compatibility conditions that determine whether
logarithmic terms occur.

### 1.2 The worked example

Throughout the principal worked example, we consider

\[
a=1,\qquad b=2,\qquad c=4.
\]

The corresponding differential equation is

\[
\boxed{
z(1-z)y''+4(1-z)y'-2y=0.
}
\]

The purpose of this example is to compare two different resonant
situations:

- At \(z=0\), the integer difference between the indicial roots
  is compatible, and two independent logarithm-free solutions exist.
- At \(z=1\), the integer difference is incompatible with an
  ordinary Frobenius series for the smaller exponent, and a
  logarithmic solution is required.

The distinction illustrates an important principle: an integer
difference between indicial roots does not, by itself, imply the
presence of a logarithmic term. The recurrence compatibility
condition must also be examined.

### 1.3 Organization

We first construct the solutions at \(z=0\), then transform the
equation to a local variable near \(z=1\). The resulting solutions
will be checked symbolically and numerically. Wronskians will be
used to establish their linear independence.

The general resonance framework is discussed in Chapter 7.
The exact hypergeometric representation of the worked example is
also treated in Chapter 4.

## 2. Frobenius Framework at \(z=0\)

### 2.1 Indicial equation

For the worked equation

\[
z(1-z)y''+4(1-z)y'-2y=0,
\]

we seek a Frobenius solution of the form

\[
y(z)=z^r\sum_{n=0}^{\infty}A_nz^n,
\qquad A_0\ne0.
\]

Substitution and comparison of the lowest power of \(z\) give

\[
r(r-1)+4r=0,
\]

so the indicial equation is

\[
\boxed{r(r+3)=0}.
\]

The two indicial roots are

\[
\boxed{r_1=0,\qquad r_2=-3}.
\]

### 2.2 Recurrence relation

Substituting the Frobenius series into the differential equation
and comparing coefficients gives

\[
(n+r)(n+r+3)A_n
=(n+r)(n+r+1)A_{n-1},
\qquad n\geq1.
\]

The two roots differ by the positive integer \(3\). We therefore
examine the recurrence separately for each root.

### 2.3 First solution: the root \(r=0\)

For \(r=0\), the recurrence becomes

\[
n(n+3)A_n=n(n+1)A_{n-1}.
\]

For \(n\geq1\),

\[
A_n=\frac{n+1}{n+3}A_{n-1}.
\]

Choosing \(A_0=1\), successive application gives

\[
A_1=\frac12,\qquad
A_2=\frac{3}{10},\qquad
A_3=\frac15,\qquad
A_4=\frac17.
\]

The general coefficient is

\[
\boxed{A_n=\frac{6}{(n+2)(n+3)}}.
\]

Hence the first solution is

\[
\boxed{
y_{0,1}(z)=
\sum_{n=0}^{\infty}
\frac{6}{(n+2)(n+3)}z^n
={}_2F_1(1,2;4;z),
\qquad |z|<1.
}
\]

### 2.4 Second solution: the root \(r=-3\)

For \(r=-3\), the recurrence becomes

\[
n(n-3)A_n=(n-3)(n-2)A_{n-1}.
\]

We examine the initial indices.

For \(n=1\),

\[
-2A_1=2A_0,
\qquad A_1=-A_0.
\]

For \(n=2\),

\[
-2A_2=0,
\qquad A_2=0.
\]

At the resonant index \(n=3\), both sides vanish:

\[
0=0.
\]

Thus the compatibility condition is satisfied. We may choose
\(A_3=0\). The recurrence then gives \(A_n=0\) for every
\(n\geq4\).

Taking \(A_0=1\), the resulting Frobenius solution is

\[
y_{0,2}(z)=z^{-3}(1-z).
\]

Therefore,

\[
\boxed{y_{0,2}(z)=\frac{1-z}{z^3}}.
\]

The resonance at \(z=0\) is compatible: two independent
logarithm-free Frobenius solutions exist.

### 2.5 General solution near \(z=0\)

The two Frobenius solutions obtained above are

\[
y_{0,1}(z)={}_2F_1(1,2;4;z),
\qquad
y_{0,2}(z)=\frac{1-z}{z^3}.
\]

Both functions satisfy the differential equation on the interval \(0<z<1\).

In the next section, their linear independence will be established by computing their Wronskian. Consequently, they will form a fundamental system of solutions on this interval, and their linear combination will give the general solution of the differential equation.


### 2.6 Wronskian and linear independence at \(z=0\)

The two Frobenius solutions obtained in the preceding sections are

\[
y_{0,1}(z)={}_2F_1(1,2;4;z),
\qquad
y_{0,2}(z)=\frac{1-z}{z^3}.
\]

Their Wronskian is defined by

\[
W(y_{0,1},y_{0,2})(z)
=
y_{0,1}(z)y_{0,2}'(z)
-y_{0,1}'(z)y_{0,2}(z).
\]

Dividing the differential equation by \(z(1-z)\), we obtain

\[
y''+\frac{4}{z}y'
-\frac{2}{z(1-z)}y=0.
\]

By Abel's identity,

\[
W'(z)=-\frac{4}{z}W(z).
\]

Integration gives

\[
W(z)=\frac{C}{z^4},
\]

where \(C\) is a constant.

To determine \(C\), we use the expansions of the two solutions near \(z=0\):

\[
y_{0,1}(z)=1+\frac12z+O(z^2),
\]

and

\[
y_{0,1}'(z)=\frac12+O(z).
\]

The second solution is explicitly

\[
y_{0,2}(z)=z^{-3}-z^{-2},
\]

so that

\[
y_{0,2}'(z)=-3z^{-4}+2z^{-3}.
\]

Consequently,

\[
\begin{aligned}
\lim_{z\to0^+}z^4W(y_{0,1},y_{0,2})(z)
&=
\lim_{z\to0^+}z^4
\left(y_{0,1}y_{0,2}'-y_{0,1}'y_{0,2}\right)\\
&=-3.
\end{aligned}
\]

It follows that

\[
\boxed{
W(y_{0,1},y_{0,2})(z)=-\frac{3}{z^4}.
}
\]

Since this Wronskian is nonzero for every \(z\in(0,1)\), the two solutions are linearly independent on that interval.

Thus, they form a fundamental system of solutions, and the general solution on \(0<z<1\) is

\[
\boxed{
y(z)=C_1\,{}_2F_1(1,2;4;z)
+C_2\,\frac{1-z}{z^3}.
}
\]

**Figure 8.1. Frobenius solutions near the regular singular point \(z=0\).**

![Frobenius solutions at z=0](../../figures/chapter8/frobenius_solutions_at_zero.png)

## 3. Frobenius Framework at \(z=1\)

### 3.1 Transformation to a local variable

To investigate the singular point \(z=1\), introduce

\[
x=1-z,\qquad u(x)=y(1-x).
\]

The derivatives satisfy

\[
y'(z)=-u'(x),\qquad y''(z)=u''(x).
\]

The differential equation consequently becomes

\[
\boxed{x(1-x)u''-4xu'-2u=0.}
\]

The singular point \(z=1\) is now represented by \(x=0\).

### 3.2 Indicial equation at \(x=0\)

We seek a Frobenius solution

\[
u(x)=x^r\sum_{n=0}^{\infty}A_nx^n,
\qquad A_0\ne0.
\]

Substitution into the transformed equation and comparison
of the lowest power of \(x\) give

\[
r(r-1)=0.
\]

Thus, the indicial roots are

\[
\boxed{r_1=0,\qquad r_2=1}.
\]

The roots differ by one, so this is another resonant case.

### 3.3 Recurrence relation

Substitution of the Frobenius series gives

\[
\boxed{
(n+r)(n+r-1)A_n
=(n+r)(n+r+1)A_{n-1},
\qquad n\geq1.
}
\]

We now examine the larger and smaller indicial roots
separately to determine whether ordinary Frobenius series
are compatible.

### 3.4 First solution: the larger root \(r=1\)

For \(r=1\), the recurrence becomes

\[
n(n+1)A_n=(n+1)(n+2)A_{n-1}.
\]

For \(n\geq1\),

\[
A_n=\frac{n+2}{n}A_{n-1}.
\]

Choosing \(A_0=1\), iteration gives

\[
A_n=\frac{(n+1)(n+2)}{2}.
\]

Consequently,

\[
u_1(x)=x\sum_{n=0}^{\infty}
\frac{(n+1)(n+2)}{2}x^n.
\]

Using the power-series identity

\[
\sum_{n=0}^{\infty}(n+1)(n+2)x^n
=\frac{2}{(1-x)^3},
\qquad |x|<1,
\]

we obtain

\[
\boxed{u_1(x)=\frac{x}{(1-x)^3}}.
\]

In the original variable \(z=1-x\), this solution is

\[
\boxed{y_{1,1}(z)=\frac{1-z}{z^3}}.
\]

### 3.5 The smaller root \(r=0\): incompatibility

For \(r=0\), the recurrence becomes

\[
n(n-1)A_n=n(n+1)A_{n-1}.
\]

At the first index, \(n=1\), we obtain

\[
0=2A_0.
\]

This contradicts the Frobenius requirement \(A_0\ne0\).
Consequently, an ordinary Frobenius series corresponding
to the smaller root \(r=0\) cannot exist.

The recurrence is therefore incompatible, and a logarithmic
term is required in the second local solution.

This contrasts with the compatible resonance at \(z=0\):
although both singular points have indicial roots whose
difference is an integer, their recurrence compatibility
conditions lead to different types of local solutions.

### 3.6 Construction of the logarithmic solution

Since the ordinary Frobenius series for the smaller root
\(r=0\) is incompatible, we seek a second solution of the form

\[
u_2(x)=v(x)+C u_1(x)\ln x,
\]

where

\[
v(x)=\sum_{n=0}^{\infty}A_nx^n,
\qquad
u_1(x)=\frac{x}{(1-x)^3}.
\]

Define the differential operator

\[
L[u]=x(1-x)u''-4xu'-2u.
\]

Because \(L[u_1]=0\), direct differentiation gives

\[
L[u_1\ln x]=\frac{1+x}{(1-x)^3}.
\]

The condition \(L[u_2]=0\) therefore becomes

\[
L[v]=-C\frac{1+x}{(1-x)^3}.
\]

We use the expansion

\[
\frac{1+x}{(1-x)^3}
=\sum_{n=1}^{\infty}n^2x^{n-1},
\qquad |x|<1.
\]

Substitution of \(v(x)=\sum_{n=0}^{\infty}A_nx^n\)
into the differential operator gives

\[
L[v]=
\sum_{n=1}^{\infty}
n\big[(n-1)A_n-(n+1)A_{n-1}\big]x^{n-1}.
\]

Comparing coefficients yields

\[
\boxed{
(n-1)A_n-(n+1)A_{n-1}=-Cn,
\qquad n\geq1.
}
\]

At \(n=1\), this relation becomes

\[
-2A_0=-C.
\]

Choosing \(A_0=1\), we obtain

\[
\boxed{C=2}.
\]

For \(n\geq2\), the recurrence is

\[
(n-1)A_n-(n+1)A_{n-1}=-2n.
\]

The coefficient \(A_1\) remains free at this stage. We choose
\(A_1=3\), which gives

\[
A_n=2n+1,\qquad n\geq0.
\]

Consequently,

\[
v(x)=\sum_{n=0}^{\infty}(2n+1)x^n
=\frac{1+x}{(1-x)^2}.
\]

The second local solution is therefore

\[
\boxed{
u_2(x)=
\frac{1+x}{(1-x)^2}
+\frac{2x\ln x}{(1-x)^3}.
}
\]

This construction establishes the logarithmic solution
directly from the differential equation.

**Figure 8.2. Frobenius solutions near the regular singular point \(z=1\).**

![Frobenius solutions at z=1](../../figures/chapter8/frobenius_solutions_at_one.png)

The figure compares the two local solutions in the variable
\(x=1-z\). The first solution tends to zero as \(x\to0^+\),
whereas the logarithmic solution approaches the finite value
\(1\). This illustrates that the presence of a logarithmic
term does not necessarily imply divergence at the singular point.

**Figure 8.3. Behaviour of the logarithmic contribution near \(z=1\).**

![Logarithmic contribution at z=1](../../figures/chapter8/logarithmic_contribution_at_one.png)

The logarithmic contribution tends to zero as \(x\to0^+\),
since \(x\ln x\to0\). Thus, despite the logarithmic factor,
the complete second local solution has the finite limit
\(\displaystyle \lim_{x\to0^+}u_2(x)=1\).

### 3.7 Wronskian and linear independence at \(z=1\)

The two local solutions are

\[
u_1(x)=\frac{x}{(1-x)^3},
\]

\[
u_2(x)=\frac{1+x}{(1-x)^2}
+\frac{2x\ln x}{(1-x)^3}.
\]

Dividing the transformed differential equation by
\(x(1-x)\), we obtain

\[
u''-\frac{4}{1-x}u'
-\frac{2}{x(1-x)}u=0.
\]

By Abel's identity, the Wronskian satisfies

\[
W_x'(u_1,u_2)=\frac{4}{1-x}W_x(u_1,u_2).
\]

Integration gives

\[
W_x(u_1,u_2)=\frac{C}{(1-x)^4}.
\]

As \(x\to0^+\),

\[
u_1(x)\sim x,\qquad u_1'(x)\to1,
\]

\[
u_2(x)\to1,\qquad xu_2'(x)\to0.
\]

It follows that

\[
\lim_{x\to0^+}W_x(u_1,u_2)=-1.
\]

Therefore,

\[
\boxed{
W_x(u_1,u_2)=-\frac{1}{(1-x)^4}.
}
\]

Returning to \(z=1-x\), the two solutions become

\[
 y_{1,1}(z)=\frac{1-z}{z^3},
\]

\[
 y_{1,2}(z)=\frac{2-z}{z^2}
+\frac{2(1-z)\ln(1-z)}{z^3}.
\]

Because \(dx/dz=-1\), the Wronskian changes sign:

\[
\boxed{
W_z( y_{1,1}, y_{1,2})=\frac{1}{z^4}.
}
\]

It is nonzero for \(0<z<1\), establishing the linear
independence of the two solutions.

The general solution on this interval can consequently
be expressed as

\[
\boxed{
y(z)=C_1 y_{1,1}(z)+C_2  y_{1,2}(z)
}
\]

## 4. Connection with the Gauss Hypergeometric Function

### 4.1 Exact representation

For the parameters \(a=1\), \(b=2\), and \(c=4\),
the exact representation established in Chapter 4 is

\[
{}_2F_1(1,2;4;z)
=
\frac{3(2-z)}{z^2}
+\frac{6(1-z)\ln(1-z)}{z^3},
\qquad 0<z<1.
\]

The logarithmic solution constructed in Section 3 is

\[
 y_{1,2}(z)=
\frac{2-z}{z^2}
+\frac{2(1-z)\ln(1-z)}{z^3}.
\]

Comparison gives the identity

\[
\boxed{
{}_2F_1(1,2;4;z)=3y_{1,2}(z).
}
\]

Thus, the Gauss hypergeometric function is proportional to
the logarithmic Frobenius solution at \(z=1\).


### 4.2 Behaviour as \(z\to1^-\)

Using the local variable \(x=1-z\), the exact representation becomes

\[
{}_2F_1(1,2;4;1-x)
=
3\frac{1+x}{(1-x)^2}
+
\frac{6x\ln x}{(1-x)^3}.
\]

Since

\[
\lim_{x\to0^+}x\ln x=0,
\]

we immediately obtain

\[
\boxed{
\lim_{z\to1^-}{}_2F_1(1,2;4;z)=3.
}
\]

We now derive a more precise description of the behaviour near
\(z=1\). Using the expansions

\[
\frac{1+x}{(1-x)^2}
=
1+3x+5x^2+O(x^3)
\]

and

\[
\frac{1}{(1-x)^3}
=
1+3x+O(x^2),
\]

we obtain

\[
{}_2F_1(1,2;4;1-x)
=
3+6x\ln x+9x
+O(x^2|\ln x|).
\]

Returning to the original variable \(z\), this gives

\[
\boxed{
\begin{aligned}
{}_2F_1(1,2;4;z)
={}&3+6(1-z)\ln(1-z)\\
&+9(1-z)
+O\!\left((1-z)^2|\ln(1-z)|\right).
\end{aligned}
}
\]

This expansion describes how the function approaches its finite
limiting value.

We also examine its derivative. Differentiating the exact
representation with respect to \(x\), we obtain

\[
\frac{d}{dx}{}_2F_1(1,2;4;1-x)
=
6\ln x+15+o(1),
\qquad x\to0^+.
\]

Since \(x=1-z\), the chain rule gives

\[
\frac{d}{dz}{}_2F_1(1,2;4;z)
=
-6\ln(1-z)-15+o(1).
\]

Consequently,

\[
\boxed{
\lim_{z\to1^-}
\frac{d}{dz}{}_2F_1(1,2;4;z)
=+\infty.
}
\]

Thus, the hypergeometric function approaches the finite value
\(3\), while its derivative becomes unbounded as \(z\to1^-\).
This illustrates an important feature of logarithmic behaviour
at a regular singular point: the presence of a logarithmic term
does not necessarily imply that the function itself diverges.


### 4.3 Concluding Remarks

This chapter has presented a detailed Frobenius analysis of the Gauss hypergeometric differential equation for the parameters \(a=1\), \(b=2\), and \(c=4\), with particular attention to the regular singular points \(z=0\) and \(z=1\).

At \(z=0\), the indicial roots are \(r=0\) and \(r=-3\). Both roots lead to linearly independent solutions, and the general solution is expressed as a linear combination of the corresponding Frobenius solutions.

At \(z=1\), the indicial roots are \(r=0\) and \(r=1\). The larger root produces an ordinary Frobenius solution, whereas the recurrence relation associated with the smaller root is incompatible. This incompatibility requires the construction of a logarithmic second solution.

The resulting local solutions at \(z=1\) provide an explicit representation of the general solution. Moreover, comparison with the exact representation of the Gauss hypergeometric function establishes that

\[
{}_2F_1(1,2;4;z)=3y_{1,2}(z).
\]

Finally, the asymptotic analysis shows that the hypergeometric function approaches the finite value \(3\) as \(z\to1^-\), even though its derivative tends to \(+\infty\). This demonstrates how a logarithmic contribution can produce an unbounded derivative while the solution itself remains finite.

The example therefore illustrates the principal features of Frobenius theory at regular singular points, including indicial roots, recurrence compatibility, logarithmic solutions, and the local behaviour of solutions near singularities.
