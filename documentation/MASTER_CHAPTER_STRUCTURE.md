# Master Chapter Structure
## Classical Gauss Hypergeometric Function

This document is the master organizational index for the mathematical
development of the classical Gauss hypergeometric function

\[
{}_2F_1(a,b;c;z).
\]

It organizes the project into thirteen chapters. It does not replace the
original research roadmap in the README, and it does not imply that every
chapter has been fully developed or audited.

---

## Status Definitions

- **Completed:** The principal analytical work, required verification,
  and documentation for the current chapter scope are in place.
- **In progress:** Substantial mathematical work exists, but the chapter
  still requires development or completion.
- **To audit:** Relevant foundational material exists, but it needs a
  systematic mathematical and documentary review.
- **Planned:** The chapter has not yet been developed.

---

## Master Chapter Index

| Chapter | Subject | Status |
|---|---|---|
| 1 | Gamma and Beta Functions | Completed |
| 2 | Gauss Hypergeometric Series and Convergence | Completed |
| 3 | Special Cases and Euler Integral | Completed |
| 4 | Pfaff's and Euler's Transformations | Completed |
| 5 | Frobenius Solutions at Infinity | Completed |
| 6 | Gauss Hypergeometric Differential Equation | Completed |
| 7 | Singular Points and Local Exponents | Completed |
| 8 | Frobenius Solutions at Zero and One | In progress |
| 9 | Connection Formulas | Planned |
| 10 | Kummer's 24 Solutions | Planned |
| 11 | Analytic Continuation and Monodromy | In progress |
| 12 | Irregular Singularities and Confluent Limits | Planned |
| 13 | Applications, Inequalities and Further Research | Planned |

---

## Chapter Details and Existing Materials

### Chapter 1 — Gamma and Beta Functions
**Status: Completed**

Review the definitions, fundamental identities, recurrence relations,
Beta-Gamma relation, and relevant assumptions.

### Chapter 2 — Gauss Hypergeometric Series and Convergence
**Status: Completed**

Review the defining series, coefficient recurrence, convergence radius,
boundary behaviour, and parameter restrictions.

### Chapter 3 — Special Cases and Euler Integral
**Status: Completed**

Review elementary and special cases, Euler's integral representation,
and the conditions under which the integral is valid.

### Chapter 4 — Pfaff's and Euler's Transformations
**Status: Completed**

Existing materials include:

- `proofs/euler_transformation_proof.md`
- `theory/euler_transformation_verification.md`
- `scripts/verify_euler_transformation.py`
- `figures/euler_transformation_verification.png`

The Euler transformation has an analytical proof and high-precision
numerical verification. The Pfaff transformation is included in the
foundational project work.

### Chapter 5 — Frobenius Solutions at Infinity
**Status: Completed**

Existing materials include:

- `theory/chapter5/frobenius_at_infinity.md`
- `proofs/chapter5/second_solution_at_infinity.md`
- `documentation/chapter5/chapter5_complete_report.md`
- `documentation/chapter5/second_solution_high_precision_verification.md`
- `documentation/chapter5/second_solution_symbolic_verification.md`
- `scripts/chapter5/`
- `figures/chapter5/`

The chapter develops the transformation \(w=1/z\), the indicial
equation, the Frobenius recurrence, the resonant example, reduction
of order, the Wronskian, and asymptotic behaviour at infinity.

### Chapter 6 — Gauss Hypergeometric Differential Equation
**Status: Completed**

Existing materials include:

- `proofs/hypergeometric_differential_equation_proof.md`
- `theory/hypergeometric_differential_equation_verification.md`
- `scripts/verify_hypergeometric_differential_equation.py`
- `figures/hypergeometric_differential_equation.png`

The analytical power-series derivation, coefficient recurrence,
parameter restrictions, and numerical verification have been
documented. The proof was clarified to distinguish the initial
power-series disk from analytic continuation.

### Chapter 7 — Singular Points and Local Exponents
**Status: Completed**

Systematically classify the singular points \(0\), \(1\), and
\(\infty\), derive their local exponents, and establish the
regular-singular structure.

### Chapter 8 — Frobenius Solutions at Zero and One
**Status: In progress**

Existing materials include:

- `documentation/frobenius_solutions_verification.md`
- `scripts/verify_frobenius_solutions.py`
- `scripts/plot_frobenius_solutions.py`
- `figures/frobenius_solutions.png`
- `figures/frobenius_wronskian.png`
- `figures/frobenius_wronskian_error.png`

The work at \(z=0\) includes a worked resonant example, two
independent solutions, and Wronskian verification. Local behaviour
at \(z=1\) has also been investigated for a particular parameter
choice. The general theory and its cases still require completion.

### Chapter 9 — Connection Formulas
**Status: Planned**

Develop and verify the connection formulas relating local solutions
about different singular points, including the necessary parameter
conditions and exceptional cases.

### Chapter 10 — Kummer's 24 Solutions
**Status: Planned**

Develop the 24 Kummer solutions, their transformations, parameter
restrictions, and relationships to the local solution bases.

### Chapter 11 — Analytic Continuation and Monodromy
**Status: In progress**

Existing materials include:

- `documentation/analytic_continuation_verification.md`
- `scripts/verify_analytic_continuation.py`
- `scripts/verify_analytic_ode.py`
- `scripts/verify_derivative_singularity.py`
- `scripts/verify_corrected_derivative_limit.py`
- `scripts/verify_sharp_derivative_asymptotic.py`
- `scripts/plot_analytic_continuation.py`
- `figures/analytic_continuation_behavior.png`
- `figures/derivative_asymptotic_limit.png`

The existing work studies an exact representation and logarithmic
behaviour near \(z=1\) for a particular example. General analytic
continuation, branch structure, connection behaviour, and monodromy
remain to be developed.

### Chapter 12 — Irregular Singularities and Confluent Limits
**Status: Planned**

Study irregular singularities, asymptotic solutions, Thomé expansions,
and confluent limits leading to confluent hypergeometric equations.

### Chapter 13 — Applications, Inequalities and Further Research
**Status: Planned**

Collect applications, inequalities, further analytical questions,
and potential original research directions.

---

## Project-Wide Mathematical Standards

Every substantial result should include, as appropriate:

1. A complete analytical derivation or proof.
2. Explicit assumptions and parameter restrictions.
3. High-precision numerical verification.
4. Graphs or visualizations supporting the verified result.
5. Clear documentation of the method and conclusions.
6. A distinction between established results and original findings.

Numerical agreement is supporting evidence; it is not a substitute
for an analytical proof or a rigorous certificate when one is required.

---

## Maintenance Rules

- Preserve the original research roadmap in `README.md`.
- Do not renumber or relocate existing files merely to match this index.
- Update chapter statuses only after reviewing the relevant mathematics
  and supporting documentation.
- Add links to new chapter materials as they are created.
- Keep the classical Gauss hypergeometric project separate from
  generalized and \(k\)-special-functions projects.
