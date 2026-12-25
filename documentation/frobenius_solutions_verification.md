# Numerical Verification of the Frobenius Solutions

## 1. Problem statement

We consider the Gauss hypergeometric differential equation

\[
z(1-z)y''+4(1-z)y'-2y=0.
\]

The parameters are

\[
a=1,\qquad b=2,\qquad c=4.
\]

The two Frobenius solutions obtained analytically are

\[
y_1(z)={}_2F_1(1,2;4;z),
\]

and

\[
y_2(z)=\frac{1-z}{z^3}.
\]

The analytical Wronskian is

\[
W(y_1,y_2)(z)=-\frac{3}{z^4}.
\]

This report documents their independent numerical verification.

## 2. Numerical methodology

The verification was performed using Python and the `mpmath` library.

Numerical precision:

- Decimal precision: 80 digits.
- Test interval: \(0.1\leq z\leq 0.9\).
- Number of test points: 9.
- Absolute error tolerance: \(10^{-70}\).

The differential equation residual was defined by

\[
R[y](z)=z(1-z)y''(z)+4(1-z)y'(z)-2y(z).
\]

For each solution, we evaluated

\[
|R[y](z)|.
\]

The Wronskian was computed numerically using

\[
W_{\mathrm{num}}(z)
=y_1(z)y_2'(z)-y_2(z)y_1'(z).
\]

It was compared with the theoretical expression

\[
W_{\mathrm{exact}}(z)=-\frac{3}{z^4}.
\]

The absolute Wronskian error was

\[
E_W(z)=
\left|W_{\mathrm{num}}(z)-W_{\mathrm{exact}}(z)\right|.
\]

## 3. Verification results

### 3.1 First Frobenius solution

For

\[
y_1(z)={}_2F_1(1,2;4;z),
\]

the maximum residual over the nine test points was

\[
\boxed{
\max |R[y_1](z)|
=8.4337583545844185795\times10^{-81}.
}
\]

Since this value is smaller than \(10^{-70}\), the numerical test passes.

### 3.2 Second Frobenius solution

For

\[
y_2(z)=\frac{1-z}{z^3},
\]

the maximum residual was

\[
\boxed{
\max |R[y_2](z)|
=1.4033773902028472516\times10^{-76}.
}
\]

This value is also smaller than \(10^{-70}\).

Therefore, the second numerical test passes.

### 3.3 Wronskian verification

The maximum absolute error between the numerical and theoretical Wronskians was

\[
\boxed{
\max E_W(z)
=2.1590421387736111563\times10^{-78}.
}
\]

This is smaller than the prescribed tolerance.

The Wronskian verification therefore passes.

## 4. Summary of numerical results

| Verification | Maximum error | Tolerance | Result |
|---|---:|---:|---|
| First solution | \(8.434\times10^{-81}\) | \(10^{-70}\) | PASS |
| Second solution | \(1.403\times10^{-76}\) | \(10^{-70}\) | PASS |
| Wronskian | \(2.159\times10^{-78}\) | \(10^{-70}\) | PASS |

All three numerical tests passed.

## 5. Graphical verification

Three figures were generated.

### Figure 1. The two independent Frobenius solutions

File:

`figures/frobenius_solutions.png`

The solutions are displayed in separate panels to preserve their individual scales and make their behavior visible.

### Figure 2. Numerical and theoretical Wronskians

File:

`figures/frobenius_wronskian.png`

The absolute values of the numerical and theoretical Wronskians are plotted on a logarithmic vertical scale.

The two curves overlap throughout the tested interval.

### Figure 3. Absolute Wronskian error

File:

`figures/frobenius_wronskian_error.png`

The absolute error is displayed on a logarithmic scale.

For visualization, numerical errors smaller than \(10^{-80}\), including exact zeros at the working precision, are displayed at the floor \(10^{-80}\). This plotting convention does not change the numerical verification results.

## 6. Mathematical conclusion

The analytical derivations established that

\[
y_1(z)={}_2F_1(1,2;4;z)
\]

and

\[
y_2(z)=\frac{1-z}{z^3}
\]

are solutions of the differential equation.

The Wronskian is

\[
W(y_1,y_2)(z)=-\frac{3}{z^4},
\]

which is nonzero for \(z\neq0\).

Consequently, the two solutions are linearly independent on every interval that does not contain the singular point \(z=0\).

The general solution on \(0<z<1\) is therefore

\[
\boxed{
y(z)=C_1{}_2F_1(1,2;4;z)
+C_2\frac{1-z}{z^3}.
}
\]

The high-precision numerical results are consistent with all the analytical conclusions.

**Final status: PASS**

The numerical verification supports the analytical Frobenius solutions and the Wronskian identity.
