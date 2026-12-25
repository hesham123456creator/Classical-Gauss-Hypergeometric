
import sympy as sp

# ============================================================
# Chapter 5: Symbolic verification of solutions at infinity
# Parameters: a=1, b=2, c=4
# ============================================================

z = sp.symbols("z", positive=True)

# Original Gauss hypergeometric differential operator
def gauss_operator(y):
    y1 = sp.diff(y, z)
    y2 = sp.diff(y, z, 2)

    return sp.simplify(
        z * (1 - z) * y2
        + 4 * (1 - z) * y1
        - 2 * y
    )


# First solution
y1 = (z - 1) / z**3

# Second solution (real branch for z > 1)
y2 = (
    -1 / z
    + 2 / z**2
    - 2 * (z - 1) * sp.log(z - 1) / z**3
)

# ------------------------------------------------------------
# 1. Verify the first solution
# ------------------------------------------------------------

residual_1 = sp.simplify(gauss_operator(y1))

# ------------------------------------------------------------
# 2. Verify the second solution
# ------------------------------------------------------------

residual_2 = sp.simplify(gauss_operator(y2))

# ------------------------------------------------------------
# 3. Verify the Wronskian
# ------------------------------------------------------------

wronskian = sp.simplify(
    y1 * sp.diff(y2, z)
    - y2 * sp.diff(y1, z)
)

expected_wronskian = -1 / z**4

wronskian_error = sp.simplify(
    wronskian - expected_wronskian
)

# ------------------------------------------------------------
# 4. Display results
# ------------------------------------------------------------

print("=" * 65)
print("CHAPTER 5: SYMBOLIC VERIFICATION AT INFINITY")
print("=" * 65)

print("\nFirst solution:")
print("y1(z) =", y1)
print("Residual =", residual_1)

print("\nSecond solution:")
print("y2(z) =", y2)
print("Residual =", residual_2)

print("\nWronskian:")
print("Computed W(z) =", wronskian)
print("Expected W(z) =", expected_wronskian)
print("Wronskian error =", wronskian_error)

# ------------------------------------------------------------
# 5. PASS / FAIL assessment
# ------------------------------------------------------------

checks = {
    "First solution satisfies the ODE": residual_1 == 0,
    "Second solution satisfies the ODE": residual_2 == 0,
    "Wronskian identity is correct": wronskian_error == 0,
}

print("\n" + "=" * 65)
print("VERIFICATION SUMMARY")
print("=" * 65)

for name, passed in checks.items():
    print(f"{name}: {'PASS' if passed else 'FAIL'}")

overall = all(checks.values())

print("\nOVERALL RESULT:", "PASS" if overall else "FAIL")
print("=" * 65)

if not overall:
    raise SystemExit("Symbolic verification failed.")
