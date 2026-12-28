# 7.8 Frobenius Theory and Resonance at the Finite Singular Points

This section develops the Frobenius recurrences at the two finite singular
points of the Gauss hypergeometric differential equation. Particular
attention is given to resonant exponent differences, compatibility
conditions, and the occurrence of logarithmic terms.

The discussion is general in the parameters \(a,b,c\). Detailed worked
examples and explicit local solutions are treated separately in Chapter 8.

The Gauss hypergeometric equation is

\[
z(1-z)y''+[c-(a+b+1)z]y'-aby=0.
\tag{7.8.1}
\]

Throughout, a Frobenius expansion is understood on a chosen local branch
when fractional powers occur.

## 7.8.1 Frobenius recurrence at \(z=0\)

Assume a Frobenius expansion of the form

\[
y(z)=\sum_{n=0}^{\infty}A_nz^{n+r},
\qquad A_0\ne0.
\]

Substitution into (7.8.1), followed by collecting equal powers of \(z\),
gives the indicial equation

\[
r(r+c-1)=0.
\]

Thus the local exponents at \(z=0\) are

\[
r_1=0,\qquad r_2=1-c.
\]

For \(n\geq1\), the coefficient recurrence is

\[
\boxed{
(n+r)(n+r+c-1)A_n
=(n+r-1+a)(n+r-1+b)A_{n-1}.
}
\tag{7.8.2}
\]

For the larger exponent \(r=0\), this becomes

\[
n(n+c-1)A_n=(n-1+a)(n-1+b)A_{n-1}.
\tag{7.8.3}
\]

When the denominator parameters are admissible, choosing \(A_0=1\)
produces

\[
A_n=\frac{(a)_n(b)_n}{(c)_n\,n!},
\]

and hence the standard solution

\[
y_1(z)={}_2F_1(a,b;c;z).
\]

For the other exponent \(r=1-c\), the recurrence is

\[
n(n+1-c)A_n=(n+a-c)(n+b-c)A_{n-1}.
\tag{7.8.4}
\]

If \(c\notin\mathbb Z\), the two exponents do not differ by an integer.
The corresponding local solutions can be written as

\[
y_1(z)={}_2F_1(a,b;c;z),
\]

\[
y_2(z)=z^{1-c}
{}_2F_1(a-c+1,b-c+1;2-c;z),
\]

subject to the usual admissibility conditions on the denominator
parameters and with a fixed branch of \(z^{1-c}\).

## 7.8.2 Resonance at \(z=0\)

When \(c\in\mathbb Z\), the exponent difference \(1-c\) is an integer.
The recurrence for the smaller exponent may then encounter a
compatibility condition.

### Case 1: \(c=m\geq2\)

The exponents are \(0\) and \(1-m\). Consider the smaller exponent
\(r=1-m\). Equation (7.8.2) becomes

\[
n(n+1-m)A_n
=(n+a-m)(n+b-m)A_{n-1}.
\tag{7.8.5}
\]

At the resonant index \(n=m-1\), the coefficient of \(A_{m-1}\)
vanishes. The recurrence therefore requires

\[
0=(a-1)(b-1)A_{m-2}.
\tag{7.8.6}
\]

The preceding recurrence relations give

\[
A_{m-2}
=A_0\prod_{j=1}^{m-2}
\frac{(a-m+j)(b-m+j)}{j(j+1-m)}.
\]

Since \(A_0\ne0\), compatibility is equivalent to

\[
(1-a)_{m-1}(1-b)_{m-1}=0.
\tag{7.8.7}
\]

Equivalently,

\[
a\in\{1,2,\ldots,m-1\}
\quad\text{or}\quad
b\in\{1,2,\ldots,m-1\}.
\]

If this condition fails, the smaller-exponent recurrence is
incompatible. By the Frobenius theory for regular singular points, the
second independent local solution then contains a logarithmic term.

If compatibility holds, the recurrence at \(n=m-1\) reduces to
\(0\cdot A_{m-1}=0\). The coefficient \(A_{m-1}\) is free and may be
chosen conveniently, for example as zero, after which the recurrence
can be continued. The resulting solution has the smaller leading
exponent \(1-m\), so it is linearly independent of the solution
associated with exponent zero.

### Case 2: \(c=1\)

The two indicial roots coincide at zero. A logarithmic second solution
is obtained from the repeated-root case of Frobenius theory.

This can also be seen from the Wronskian. In standard form, the
coefficient of \(y'\) is

\[
P(z)=\frac{c-(a+b+1)z}{z(1-z)}.
\]

Abel's identity gives

\[
W_0(z)=Kz^{-c}(1-z)^{c-a-b-1},
\tag{7.8.8}
\]

where \(K\ne0\) is constant for a fundamental pair of solutions.
For \(c=1\),

\[
W_0(z)=Kz^{-1}(1-z)^{-a-b}.
\]

The first solution \(\phi(z)={}_2F_1(a,b;1;z)\) is analytic near
zero and satisfies \(\phi(0)=1\). Reduction of order involves the
integrand \(W_0(z)/\phi(z)^2\), which behaves as \(K/z+O(1)\).
Its integral therefore contains \(\log z\). Thus the second
independent solution necessarily has a logarithmic contribution.

### Case 3: \(c=1-m\leq0\), where \(m\geq1\)

The exponents are \(0\) and \(m\). The smaller exponent is now
\(r=0\). Its recurrence is

\[
n(n-m)A_n=(n+a-1)(n+b-1)A_{n-1}.
\tag{7.8.9}
\]

At \(n=m\), compatibility requires

\[
0=(a+m-1)(b+m-1)A_{m-1}.
\tag{7.8.10}
\]

The preceding coefficients satisfy

\[
A_{m-1}
=A_0\prod_{j=1}^{m-1}
\frac{(a+j-1)(b+j-1)}{j(j-m)}.
\]

Consequently, the compatibility condition is

\[
(a)_m(b)_m=0.
\tag{7.8.11}
\]

Equivalently,

\[
a\in\{0,-1,\ldots,1-m\}
\quad\text{or}\quad
b\in\{0,-1,\ldots,1-m\}.
\]

If compatibility holds, the resonant coefficient \(A_m\) is free,
because its recurrence equation is \(0\cdot A_m=0\). It can be
chosen, for example, to be zero, and the recurrence can then be
continued. The resulting solution has leading exponent zero and is
independent of the solution with leading exponent \(m\).

If compatibility fails, the second independent solution contains a
logarithmic contribution. The boundary case \(m=1\), corresponding
to \(c=0\), is included: compatibility then requires \(a=0\) or
\(b=0\).

## 7.8.3 Frobenius recurrence at \(z=1\)

Introduce the local variable

\[
x=1-z,\qquad u(x)=y(1-x).
\]

The differential equation becomes

\[
x(1-x)u''+
[a+b+1-c-(a+b+1)x]u'-abu=0.
\tag{7.8.12}
\]

Set

\[
d=c-a-b
\]

and seek a Frobenius expansion

\[
u(x)=\sum_{n=0}^{\infty}A_nx^{n+r},
\qquad A_0\ne0.
\]

The indicial roots are

\[
r_1=0,\qquad r_2=d.
\]

The coefficient recurrence is

\[
\boxed{
(n+r)(n+r-d)A_n
=(n+r-1+a)(n+r-1+b)A_{n-1}.
}
\tag{7.8.13}
\]

If \(d\notin\mathbb Z\), the two local solutions may be expressed as

\[
u_1(x)={}_2F_1(a,b;1-d;x),
\]

\[
u_2(x)=x^d{}_2F_1(c-a,c-b;1+d;x),
\]

provided the denominator parameters are admissible and a branch of
\(x^d\) has been fixed.

## 7.8.4 Resonance at \(z=1\)

The exponent difference at \(z=1\) is \(d=c-a-b\). When
\(d\in\mathbb Z\), the smaller-exponent recurrence may encounter
a compatibility condition.

### Case 1: \(d=m\geq1\)

The exponents are \(0\) and \(m\). For the smaller exponent \(r=0\),
the recurrence is

\[
n(n-m)A_n=(n+a-1)(n+b-1)A_{n-1}.
\tag{7.8.14}
\]

At \(n=m\), compatibility requires

\[
(a)_m(b)_m=0.
\tag{7.8.15}
\]

Equivalently,

\[
a\in\{0,-1,\ldots,1-m\}
\quad\text{or}\quad
b\in\{0,-1,\ldots,1-m\}.
\]

If compatibility holds, \(A_m\) is free at the resonant index and
may be chosen, for example, as zero before continuing the recurrence.
The solution with leading exponent zero is independent of the
solution with leading exponent \(m\).

If compatibility fails, the second independent solution contains
a logarithmic contribution by the Frobenius theorem.

### Case 2: \(d=0\)

The indicial root is repeated. In the variable \(x\), the coefficient
of \(u'\) in standard form is

\[
P(x)=\frac{a+b+1-c}{x}-\frac{c}{1-x}.
\]

Abel's identity gives

\[
W_1(x)=Kx^{c-a-b-1}(1-x)^{-c}
      =Kx^{d-1}(1-x)^{-c}.
\tag{7.8.16}
\]

For \(d=0\),

\[
W_1(x)=Kx^{-1}(1-x)^{-c}.
\]

The first solution
\(\phi(x)={}_2F_1(a,b;1;x)\) is analytic near zero and
\(\phi(0)=1\). The reduction-of-order integrand
\(W_1(x)/\phi(x)^2\) behaves as \(K/x+O(1)\), so its integral
contains \(\log x\). A logarithmic contribution is therefore
necessary in the second independent solution.

### Case 3: \(d=-m\leq-1\), where \(m\geq1\)

The exponents are \(-m\) and \(0\). For the smaller exponent
\(r=-m\), recurrence (7.8.13) becomes

\[
n(n-m)A_n
=(n+a-m-1)(n+b-m-1)A_{n-1}.
\tag{7.8.17}
\]

At \(n=m\), compatibility requires

\[
(a-m)_m(b-m)_m=0.
\tag{7.8.18}
\]

Equivalently,

\[
a\in\{1,2,\ldots,m\}
\quad\text{or}\quad
b\in\{1,2,\ldots,m\}.
\]

If compatibility holds, the resonant coefficient \(A_m\) is free
and can be chosen conveniently before the recurrence is continued.
The resulting smaller-exponent solution is independent of the
solution with exponent zero. If compatibility fails, the second
independent solution contains a logarithmic contribution.

## 7.8.5 General interpretation of the compatibility conditions

The preceding calculations illustrate the general Frobenius
alternative for two integer-separated indicial roots at a regular
singular point:

1. The solution associated with the larger exponent is available
   through its Frobenius recurrence, subject to the usual
   parameter-admissibility conditions.
2. The recurrence associated with the smaller exponent reaches a
   resonant index at which the coefficient of the next unknown
   coefficient vanishes.
3. If the remaining compatibility condition is satisfied, the
   recurrence can be continued. The coefficient at the resonant
   index is free and may be assigned a convenient value. The
   resulting smaller-exponent solution is linearly independent of
   the larger-exponent solution.
4. If compatibility fails, the ordinary Frobenius series with the
   smaller leading exponent cannot be continued. The standard
   Frobenius theorem then gives a second independent solution with
   a logarithmic contribution.

A compatibility condition should not be confused with a claim that
the resulting series must terminate. Termination occurs only when
additional numerator factors force subsequent coefficients to
vanish. In the compatible resonant case, the free coefficient at
the resonant index can be chosen independently.

For repeated indicial roots, the Wronskian arguments in
Sections 7.8.2 and 7.8.4 establish the logarithmic contribution
directly.

The hypergeometric closed forms displayed in the nonresonant cases
require admissible denominator parameters. The recurrence relations
provide the underlying local analysis and remain the appropriate
starting point when a displayed hypergeometric representation
requires limiting or exceptional-parameter treatment.

## 7.8.6 Computational checks

Symbolic computations with SymPy were used as supplementary checks
of selected algebraic identities and parameter cases. In particular:

- The finite-product forms of the compatibility conditions were
  checked for integer values \(m=1,\ldots,7\).
- Selected exact parameter examples from the four integer-separated
  resonance families at the two finite singular points were checked.
  The extended collection comprised 24 compatible and incompatible
  test cases.

These computations are consistency checks for selected cases; they
are not independent derivations of the general recurrences or of the
Wronskian identities. The general results in this section follow
from the analytical Frobenius substitutions and Abel's identity.


## 7.8.8 Exceptional parameters: termination and compatibility

We now combine the termination conditions for the explicitly
representable hypergeometric branches with the compatibility
conditions derived in Sections 7.8.2 and 7.8.4.

Write
\[
\mathbb Z_{\leq 0}=\{0,-1,-2,\ldots\}.
\]
A hypergeometric series with an admissible lower parameter
terminates precisely when at least one of its upper parameters
belongs to \(\mathbb Z_{\leq 0}\).

### Classification theorem

For the resonant cases at the finite singular points, the
termination and compatibility conditions are as follows.

| Case | Branch that may terminate | Termination condition | Compatibility condition for the other branch |
|---|---|---|---|
| \(z=0,\ c=m\geq2\) | Exponent \(0\) | \(a\) or \(b\in\mathbb Z_{\leq0}\) | \(a\) or \(b\in\{1,\ldots,m-1\}\) |
| \(z=0,\ c=1-m,\ m\geq1\) | Exponent \(m\) | \(a\) or \(b\in\mathbb Z_{\leq-m}\) | \(a\) or \(b\in\{1-m,\ldots,0\}\) |
| \(z=0,\ c=1\) | Exponent \(0\) | \(a\) or \(b\in\mathbb Z_{\leq0}\) | Never: the second solution is logarithmic |
| \(z=1,\ d=m\geq1\) | Exponent \(m\) | \(a\) or \(b\in\mathbb Z_{\leq-m}\) | \(a\) or \(b\in\{1-m,\ldots,0\}\) |
| \(z=1,\ d=0\) | Exponent \(0\) | \(a\) or \(b\in\mathbb Z_{\leq0}\) | Never: the second solution is logarithmic |
| \(z=1,\ d=-m,\ m\geq1\) | Exponent \(0\) | \(a\) or \(b\in\mathbb Z_{\leq0}\) | \(a\) or \(b\in\{1,\ldots,m\}\) |

Here \(d=c-a-b\). The table lists the termination condition
for the indicated branch and, independently, the compatibility
condition for the other branch.

### Proof of the termination conditions

At \(z=0\), when \(c=m\geq2\), the exponent-zero solution is
\[
{}_2F_1(a,b;m;z).
\]
Its lower parameter is a positive integer, so it terminates
exactly when \(a\) or \(b\) belongs to \(\mathbb Z_{\leq0}\).

When \(c=1-m\), the larger-exponent solution is
\[
z^m{}_2F_1(a+m,b+m;m+1;z).
\]
Its lower parameter is positive. It terminates exactly when
\(a+m\) or \(b+m\) belongs to \(\mathbb Z_{\leq0}\), equivalently
when \(a\) or \(b\) belongs to \(\mathbb Z_{\leq-m}\).

For \(c=1\), the exponent-zero solution is
\[
{}_2F_1(a,b;1;z),
\]
which terminates exactly when \(a\) or \(b\) belongs to
\(\mathbb Z_{\leq0}\).

At \(z=1\), use \(x=1-z\). If \(d=m\geq1\), the
larger-exponent solution is
\[
x^m{}_2F_1(a+m,b+m;m+1;x),
\]
and its termination condition is again
\(a\) or \(b\in\mathbb Z_{\leq-m}\).

If \(d=0\), the exponent-zero solution is
\[
{}_2F_1(a,b;1;x),
\]
which terminates exactly when \(a\) or \(b\) belongs to
\(\mathbb Z_{\leq0}\).

Finally, if \(d=-m\leq-1\), the exponent-zero solution is
\[
{}_2F_1(a,b;m+1;x),
\]
which terminates exactly when \(a\) or \(b\) belongs to
\(\mathbb Z_{\leq0}\).

All the lower parameters in these displayed terminating
representations are positive integers. In contrast, the
formal hypergeometric expressions for certain smaller-exponent
branches have nonpositive integer lower parameters and must
not be treated as ordinary defining series. Their construction
is governed by the Frobenius recurrences.

### Proof of the compatibility conditions and finite solutions

The compatibility conditions are precisely those obtained from
the critical-index recurrences in Sections 7.8.2 and 7.8.4:

- For \(c=m\geq2\), compatibility is equivalent to
  \[
  (1-a)_{m-1}(1-b)_{m-1}=0.
  \]
  If it holds, choose the free coefficient \(A_{m-1}=0\).
  The subsequent recurrence then gives zero coefficients.
  The smaller-exponent solution is a finite Laurent polynomial
  of the form
  \[
  z^{1-m}\sum_{n=0}^{m-2}A_nz^n.
  \]

- For \(c=1-m\), compatibility is equivalent to
  \[
  (a)_m(b)_m=0.
  \]
  Choosing \(A_m=0\) makes all subsequent coefficients zero.
  The exponent-zero solution obtained from this recurrence is
  a polynomial of degree at most \(m-1\).

- For \(c=1\), the repeated-root Wronskian calculation in
  Section 7.8.2 gives a reduction-of-order integrand
  \(K/z+O(1)\), with \(K\ne0\). Thus the second independent
  solution necessarily contains a logarithm, even when the
  first solution terminates.

- For \(d=m\geq1\), compatibility is equivalent to
  \[
  (a)_m(b)_m=0.
  \]
  Choosing the free coefficient \(A_m=0\) gives a polynomial
  solution of degree at most \(m-1\) for the exponent-zero branch.

- For \(d=0\), the Wronskian calculation in Section 7.8.4
  gives a reduction-of-order integrand \(K/x+O(1)\).
  The second independent solution therefore necessarily
  contains a logarithm.

- For \(d=-m\leq-1\), compatibility is equivalent to
  \[
  (a-m)_m(b-m)_m=0.
  \]
  Choosing \(A_m=0\) gives a finite Laurent-polynomial
  solution of the form
  \[
  x^{-m}\sum_{n=0}^{m-2}B_nx^n
  \]
  when \(m\geq2\). For \(m=1\), the corresponding solution
  is proportional to \(x^{-1}\).

If the relevant compatibility condition fails, the smaller-
exponent recurrence is obstructed at its critical index, and
the second independent solution requires a logarithmic
contribution.

This proves the classification. \(\square\)

### Independence of termination and compatibility

The termination condition for one branch and the compatibility
condition for the other are independent. They may both hold,
with different parameters satisfying the two conditions.

For example, take \(m=3\):

| Case | Parameters \((a,b)\) | Termination | Compatibility |
|---|---|---|---|
| I | \((-2,2)\) | \(a=-2\) | \(b=2\) |
| II | \((-3,-1)\) | \(a=-3\) | \(b=-1\) |
| IV-A | \((-3,-1)\) | \(a=-3\) | \(b=-1\) |
| IV-C | \((-2,2)\) | \(a=-2\) | \(b=2\) |

Thus, a polynomial branch does not prevent the other branch
from being log-free when its compatibility condition is
satisfied. Conversely, in the repeated-root cases, termination
of the first solution does not remove the logarithm from the
second solution.

The computational checks reported in Section 7.8.6 support
selected instances of this classification; the general
conditions follow from the analytical recurrences and
Wronskian arguments above.

## 7.8.9 Conclusion

The Frobenius analysis at \(z=0\) and \(z=1\) gives the local
exponents and coefficient recurrences for the Gauss hypergeometric
equation. When the exponent difference is an integer, the recurrence
for the smaller exponent produces a compatibility condition.
Compatibility permits a second Frobenius solution, while failure
of compatibility leads to a logarithmic contribution in the second
independent solution. Repeated roots also produce logarithmic
solutions, as shown by the local Wronskian.

This general theory provides the framework for the explicit local
solutions and worked examples developed in Chapter 8.
