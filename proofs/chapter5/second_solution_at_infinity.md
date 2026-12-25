
# Second Independent Solution at Infinity

## 1. The transformed differential equation

Consider the Gauss hypergeometric differential equation for

\[
a=1,\qquad b=2,\qquad c=4:
\]

\[
z(1-z)y''+4(1-z)y'-2y=0.
\]

Introduce

\[
w=\frac1z,\qquad Y(w)=y(1/w).
\]

Using the chain rule,

\[
y'=-w^2Y',\qquad
y''=w^4Y''+2w^3Y'.
\]

The transformed equation is

\[
w^2(w-1)Y''+2w(1-w)Y'-2Y=0.
\]

In standard form,

\[
Y''-\frac2wY'
-\frac{2}{w^2(w-1)}Y=0.
\]

## 2. First solution

A solution obtained from the Frobenius recurrence is

\[
Y_1(w)=w^2(1-w).
\]

Returning to the original variable,

\[
\boxed{y_1(z)=\frac{z-1}{z^3}.}
\]

## 3. Reduction of order

For an equation

\[
Y''+P(w)Y'+Q(w)Y=0,
\]

a second solution is given by

\[
Y_2(w)=Y_1(w)
\int\frac{\exp(-\int P(w)\,dw)}{Y_1(w)^2}\,dw.
\]

Here,

\[
P(w)=-\frac2w,
\]

and consequently,

\[
\exp\left(-\int P(w)\,dw\right)=w^2.
\]

Thus,

\[
Y_2(w)=w^2(1-w)
\int\frac{dw}{w^2(1-w)^2}.
\]

Using partial fractions,

\[
\frac1{w^2(1-w)^2}
=
\frac1{w^2}+\frac2w+
\frac2{1-w}+\frac1{(1-w)^2}.
\]

Integration yields

\[
\int\frac{dw}{w^2(1-w)^2}
=
-\frac1w+2\ln w-2\ln(1-w)
+\frac1{1-w}.
\]

Therefore,

\[
Y_2(w)=w^2(1-w)
\left[
-\frac1w+\frac1{1-w}
+2\ln\left(\frac{w}{1-w}\right)
\right].
\]

## 4. Second solution in the original variable

Substituting \(w=1/z\), we obtain

\[
\boxed{
y_2(z)=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
}
\]

The logarithm is understood on a consistently chosen branch. For real \(z>1\), it is the ordinary real logarithm.

## 5. Linear independence

Abel's identity gives

\[
W_w(Y_1,Y_2)
=C\exp\left(-\int P(w)\,dw\right).
\]

The reduction-of-order construction gives \(C=1\). Hence,

\[
W_w(Y_1,Y_2)=w^2.
\]

Since

\[
\frac{dw}{dz}=-w^2,
\]

the Wronskian in the original variable is

\[
W_z(y_1,y_2)
=
\frac{dw}{dz}W_w(Y_1,Y_2).
\]

Therefore,

\[
\boxed{
W_z(y_1,y_2)=-\frac1{z^4}.
}
\]

It follows that the two solutions are linearly independent wherever \(z\ne0\) in their common domain.

## 6. Fundamental system near infinity

A fundamental system of solutions is

\[
\boxed{
\begin{aligned}
y_1(z)&=\frac{z-1}{z^3},\\[2mm]
y_2(z)&=-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
\end{aligned}
}
\]

Thus, the general solution is

\[
\boxed{
y(z)=C_1y_1(z)+C_2y_2(z).
}
\]

## 7. Interpretation of resonance

The indicial roots at \(w=0\) are \(r=1\) and \(r=2\), whose difference is an integer.

The recurrence for the smaller root encounters an obstruction. The reduction-of-order calculation establishes the corresponding logarithmic contribution explicitly.

The logarithmic term is therefore a genuine feature of the second independent local solution.

**Conclusion:** The two independent solutions at infinity have been derived analytically, and their linear independence has been established through the Wronskian.
