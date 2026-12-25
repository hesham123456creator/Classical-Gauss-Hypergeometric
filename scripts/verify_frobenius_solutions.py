"""
Numerical verification of the Frobenius solutions for

    z(1-z)y'' + 4(1-z)y' - 2y = 0.

Solutions:
    y1(z) = 2F1(1, 2; 4; z)
    y2(z) = (1-z)/z^3

We also verify:
    W(y1, y2)(z) = -3/z^4

All calculations use 80 decimal digits.
"""

import mpmath as mp


# ---------------------------------------------------------
# 1. Numerical precision and parameters
# ---------------------------------------------------------

mp.mp.dps = 80

A = mp.mpf(1)
B = mp.mpf(2)
C = mp.mpf(4)

TEST_POINTS = [
    mp.mpf("0.1"),
    mp.mpf("0.2"),
    mp.mpf("0.3"),
    mp.mpf("0.4"),
    mp.mpf("0.5"),
    mp.mpf("0.6"),
    mp.mpf("0.7"),
    mp.mpf("0.8"),
    mp.mpf("0.9"),
]

TOL = mp.mpf("1e-70")


# ---------------------------------------------------------
# 2. Define the two solutions
# ---------------------------------------------------------

def y1(z):
    """First Frobenius solution."""
    return mp.hyp2f1(A, B, C, z)


def y2(z):
    """Second Frobenius solution."""
    return (1 - z) / z**3


# ---------------------------------------------------------
# 3. Define the differential equation residual
# ---------------------------------------------------------

def differential_residual(y, z):
    """
    Evaluate the residual

        R[y] = z(1-z)y'' + 4(1-z)y' - 2y.
    """
    first_derivative = mp.diff(y, z)
    second_derivative = mp.diff(y, z, 2)

    return (
        z * (1 - z) * second_derivative
        + 4 * (1 - z) * first_derivative
        - 2 * y(z)
    )


# ---------------------------------------------------------
# 4. Verify the first solution
# ---------------------------------------------------------

print("=" * 72)
print("VERIFICATION OF THE FIRST FROBENIUS SOLUTION")
print("=" * 72)

max_residual_y1 = mp.mpf(0)

for z in TEST_POINTS:
    residual = abs(differential_residual(y1, z))
    max_residual_y1 = max(max_residual_y1, residual)

    print(
        f"z = {mp.nstr(z, 4):>5} | "
        f"|R[y1](z)| = {mp.nstr(residual, 12)}"
    )

print("\nMaximum residual for y1:")
print(mp.nstr(max_residual_y1, 20))

print("RESULT:", "PASS" if max_residual_y1 < TOL else "FAIL")


# ---------------------------------------------------------
# 5. Verify the second solution
# ---------------------------------------------------------

print("\n" + "=" * 72)
print("VERIFICATION OF THE SECOND FROBENIUS SOLUTION")
print("=" * 72)

max_residual_y2 = mp.mpf(0)

for z in TEST_POINTS:
    residual = abs(differential_residual(y2, z))
    max_residual_y2 = max(max_residual_y2, residual)

    print(
        f"z = {mp.nstr(z, 4):>5} | "
        f"|R[y2](z)| = {mp.nstr(residual, 12)}"
    )

print("\nMaximum residual for y2:")
print(mp.nstr(max_residual_y2, 20))

print("RESULT:", "PASS" if max_residual_y2 < TOL else "FAIL")


# ---------------------------------------------------------
# 6. Verify the Wronskian
# ---------------------------------------------------------

print("\n" + "=" * 72)
print("WRONSKIAN VERIFICATION")
print("=" * 72)

max_wronskian_error = mp.mpf(0)

for z in TEST_POINTS:
    numerical_wronskian = (
        y1(z) * mp.diff(y2, z)
        - y2(z) * mp.diff(y1, z)
    )

    theoretical_wronskian = -3 / z**4

    error = abs(
        numerical_wronskian - theoretical_wronskian
    )

    max_wronskian_error = max(max_wronskian_error, error)

    print(
        f"z = {mp.nstr(z, 4):>5} | "
        f"|W(z) + 3/z^4| = {mp.nstr(error, 12)}"
    )

print("\nMaximum Wronskian error:")
print(mp.nstr(max_wronskian_error, 20))

print(
    "RESULT:",
    "PASS" if max_wronskian_error < TOL else "FAIL"
)


# ---------------------------------------------------------
# 7. Overall conclusion
# ---------------------------------------------------------

print("\n" + "=" * 72)
print("OVERALL VERIFICATION")
print("=" * 72)

all_passed = (
    max_residual_y1 < TOL
    and max_residual_y2 < TOL
    and max_wronskian_error < TOL
)

print("Precision:", mp.mp.dps, "decimal digits")
print("Tolerance:", mp.nstr(TOL))
print("Number of test points:", len(TEST_POINTS))
print("Overall result:", "PASS" if all_passed else "FAIL")
print("=" * 72)
