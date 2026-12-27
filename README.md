# Classical Gauss Hypergeometric Function

## 1. Project Scope

A systematic mathematical study of the classical Gauss hypergeometric function

\[
{}_2F_1(a,b;c;z).
\]

The project develops the classical theory through analytical derivations, mathematical proofs, high-precision numerical verification, and graphical investigations.

Generalizations, including the \(k\)-hypergeometric function, will be considered only after establishing the classical foundations.

## 2. Research Objectives

1. Establish the fundamental theory of the Gauss hypergeometric function.
2. Study its defining series, convergence, integral representations, and transformations.
3. Investigate its differential equation and local solutions at the singular points \(0\), \(1\), and \(\infty\).
4. Develop connection formulas and Kummer's 24 solutions.
5. Study analytic continuation, monodromy, irregular singularities, and confluent limits.
6. Explore applications, inequalities, and potential original research directions.

## 3. Master Chapter Structure

The project is organized into thirteen chapters. The detailed chapter descriptions, existing materials, status definitions, and maintenance rules are maintained in:

**[Master Chapter Structure](documentation/MASTER_CHAPTER_STRUCTURE.md)**

| Chapter | Subject | Status |
|---|---|---|
| 1 | Gamma and Beta Functions | Completed |
| 2 | Gauss Hypergeometric Series and Convergence | Completed |
| 3 | Special Cases and Euler Integral | Completed |
| 4 | Pfaff's and Euler's Transformations | Completed |
| 5 | Frobenius Solutions at Infinity | Completed |
| 6 | Gauss Hypergeometric Differential Equation | Completed |
| 7 | Singular Points and Local Exponents | To audit |
| 8 | Frobenius Solutions at Zero and One | In progress |
| 9 | Connection Formulas | Planned |
| 10 | Kummer's 24 Solutions | Planned |
| 11 | Analytic Continuation and Monodromy | In progress |
| 12 | Irregular Singularities and Confluent Limits | Planned |
| 13 | Applications, Inequalities and Further Research | Planned |

## 4. Methodology and Mathematical Standards

Every substantial result should include, as appropriate:

- A complete analytical derivation or proof.
- Explicit assumptions and parameter restrictions.
- High-precision numerical verification.
- Graphs and visualizations supporting the mathematical results.
- Documentation of computational methods and conclusions.
- A distinction between established results and original derivations.

Numerical agreement is supporting evidence; it is not a substitute for analytical proof or rigorous certification when required.

## 5. Completed Mathematical Work

### Chapter 1 — Gamma and Beta Functions

The foundational study includes the Gamma and Beta functions, their definitions, recurrence relations, fundamental identities, and the Beta-Gamma relationship.

**Status: Completed.**

### Chapter 2 — Gauss Hypergeometric Series and Convergence

The study includes the defining hypergeometric series, coefficient recurrence, convergence properties, and relevant parameter restrictions.

**Status: Completed.**

### Chapter 3 — Special Cases and Euler Integral

The study includes elementary and special cases of the Gauss hypergeometric function and Euler's integral representation, together with the relevant conditions of validity.

**Status: Completed.**

### Chapter 4 — Pfaff's and Euler's Transformations

The Euler transformation is

\[
{}_2F_1(a,b;c;z)
=
(1-z)^{c-a-b}
{}_2F_1(c-a,c-b;c;z).
\]

Completed work includes:

- Analytical proof using Euler's integral representation.
- Numerical verification with 80 decimal digits of precision.
- Graphical verification over \(0\leq z\leq0.9\).
- Maximum numerical residual:

\[
1.26506375318766\times10^{-80}.
\]

The two Pfaff transformations have also been studied:

\[
{}_2F_1(a,b;c;z)
=
(1-z)^{-a}
{}_2F_1\left(a,c-b;c;\frac{z}{z-1}\right),
\]

and

\[
{}_2F_1(a,b;c;z)
=
(1-z)^{-b}
{}_2F_1\left(c-a,b;c;\frac{z}{z-1}\right).
\]

The work includes analytical derivations, numerical verification, and a worked example with

\[
a=1,\quad b=2,\quad c=4,\quad z=\frac12.
\]

Convergence of the transformed series and the role of analytic continuation are distinguished in the example.

**Status: Completed.**

### Chapter 5 — Frobenius Solutions at Infinity

For the parameter values \(a=1,\ b=2,\ c=4\), the transformed equation under \(w=1/z\) is

\[
w^2(w-1)Y''
+2w(1-w)Y'-2Y=0.
\]

The indicial roots are \(1\) and \(2\). Their integer difference leads to a resonance obstruction in the smaller-root recurrence, requiring a logarithmic second solution.

The two independent solutions are

\[
y_1(z)=\frac{z-1}{z^3},
\]

and, for real \(z>1\),

\[
y_2(z)
=
-\frac1z+\frac2{z^2}
-\frac{2(z-1)}{z^3}\ln(z-1).
\]

Their Wronskian is

\[
W(y_1,y_2)(z)=-\frac1{z^4}.
\]

Completed work includes:

- Transformation of the differential equation using \(w=1/z\).
- Indicial equation and Frobenius recurrence.
- Identification of resonance.
- Construction of the logarithmic solution by reduction of order.
- Analytical Wronskian calculation.
- Asymptotic analysis at infinity.
- Exact symbolic verification.
- High-precision numerical verification with 100 decimal digits.
- Three graphical investigations of the solutions, asymptotic behaviour, and Wronskian.

Detailed documentation:

- [Complete Chapter 5 Report](documentation/chapter5/chapter5_complete_report.md)
- [Symbolic Verification](documentation/chapter5/second_solution_symbolic_verification.md)
- [High-Precision Verification](documentation/chapter5/second_solution_high_precision_verification.md)

**Status: Completed.**

### Chapter 6 — Gauss Hypergeometric Differential Equation

The function

\[
y(z)={}_2F_1(a,b;c;z)
\]

satisfies the Gauss hypergeometric differential equation

\[
z(1-z)y''(z)
+[c-(a+b+1)z]y'(z)-aby(z)=0.
\]

Completed work includes:

- Analytical derivation using the power-series coefficient recurrence.
- Explicit discussion of parameter restrictions.
- High-precision numerical verification with 80 decimal digits.
- Six test points, including the origin, for \(a=1,\ b=2,\ c=4\):
  \[
  z=0,\ 0.1,\ 0.25,\ 0.5,\ 0.75,\ 0.9.
  \]
- Exact evaluation at the origin:
  \[
  y(0)=1,\qquad y'(0)=\frac12,\qquad y''(0)=\frac35,
  \]
  with zero differential-equation residual.
- Maximum residual in the independent series-based verification:
  \[
  5.90363084821\times10^{-80}.
  \]
- Graphical verification of the function, its first two derivatives, and the differential-equation residual.
- Maximum residual in the independent graphical verification using `mp.hyp2f1`:
  \[
  8.43375835458\times10^{-81}.
  \]

The numerical verification and graphical calculation are independent computational checks. Their results support the analytical derivation but do not replace a rigorous proof or certified numerical error bounds.

**Status: Completed.**

## 6. Additional Work in Progress

### Chapter 8 — Frobenius Solutions at Zero and One

For \(a=1,\ b=2,\ c=4\), the project has investigated the solutions

\[
y_1(z)={}_2F_1(1,2;4;z),
\qquad
y_2(z)=\frac{1-z}{z^3},
\]

with Wronskian

\[
W(y_1,y_2)(z)=-\frac{3}{z^4}.
\]

Local behaviour near \(z=1\) has also been studied through the exact representation

\[
{}_2F_1(1,2;4;z)
=
\frac{3(2-z)}{z^2}
+\frac{6(1-z)}{z^3}\ln(1-z),
\qquad 0<z<1.
\]

In particular,

\[
\lim_{z\to1^-}{}_2F_1(1,2;4;z)=3.
\]

The derivative asymptotic expansion is

\[
F'(1-x)
=
-6\ln x-15-36x\ln x-48x
+O(x^2|\ln x|).
\]

The particular examples have been investigated analytically and numerically. The general Frobenius theory at zero and one remains in progress.

Documentation:

- [Frobenius Solutions Verification](documentation/frobenius_solutions_verification.md)

**Status: In progress.**

### Chapter 11 — Analytic Continuation and Monodromy

The existing work studies an exact representation and logarithmic behaviour near \(z=1\) for a particular parameter choice.

The general theory of analytic continuation, branch structure, connection behaviour, and monodromy remains to be developed.

Documentation:

- [Analytic Continuation Verification](documentation/analytic_continuation_verification.md)

**Status: In progress.**

## 7. Current Research Priorities

The next major stages are:

1. Audit the classification of the singular points and their local exponents.
2. Complete the general Frobenius theory at \(z=0\) and \(z=1\).
3. Derive and verify connection formulas between local solution bases.
4. Develop Kummer's 24 solutions, their transformations, and parameter restrictions.
5. Investigate irregular singularities and confluent limits.
6. Develop Thomé expansions and WKB-type asymptotic methods.
7. Explore applications, inequalities, and potential original research contributions.

Connection formulas, Kummer's 24 solutions, and irregular-singularity analysis are planned research topics, not completed results.

## 8. Principal References

1. NIST Digital Library of Mathematical Functions, Chapter 15:
   https://dlmf.nist.gov/15
2. Andrews, G. E., Askey, R., and Roy, R. (1999). *Special Functions*. Cambridge University Press.
3. Erdélyi, A. et al. (1953). *Higher Transcendental Functions*, Vol. I. McGraw-Hill.
4. Temme, N. M. (1996). *Special Functions: An Introduction to the Classical Functions of Mathematical Physics*. Wiley.
5. Abramowitz, M. and Stegun, I. A. (1964). *Handbook of Mathematical Functions*. National Bureau of Standards.

The NIST Digital Library of Mathematical Functions is the principal reference for this project.

## 9. Project Organization and Maintenance

- `theory/` — mathematical theory and derivations.
- `proofs/` — analytical proofs.
- `scripts/` — numerical verification and plotting scripts.
- `figures/` — generated mathematical visualizations.
- `documentation/` — verification reports and project organization.
- `documentation/MASTER_CHAPTER_STRUCTURE.md` — authoritative thirteen-chapter index and status record.

The README provides the project overview and research roadmap. The master chapter structure provides the detailed organizational index.

Chapter statuses are updated only after reviewing the relevant mathematical work and supporting documentation.

The classical Gauss hypergeometric project remains separate from generalized and \(k\)-special-functions projects.
