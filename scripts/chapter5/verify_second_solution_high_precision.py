
import mpmath as mp

# ============================================================
# Chapter 5: High-precision verification at infinity
# Parameters: a=1, b=2, c=4
# ============================================================

mp.mp.dps = 100
TOL = mp.mpf("1e-80")

# ------------------------------------------------------------
# 1. Define the two analytical solutions
# ------------------------------------------------------------

def y1(z):
    return (z - 1) / z**3


def y2(z):
    return (
        -1 / z
        + 2 / z**2
        - 2 * (z - 1) * mp.log(z - 1) / z**3
    )


# ------------------------------------------------------------
# 2. Differential operator
# ------------------------------------------------------------

def ode_residual(f, z):
    first = mp.diff(f, z, 1)
    second = mp.diff(f, z, 2)

    return (
        z * (1 - z) * second
        + 4 * (1 - z) * first
        - 2 * f(z)
    )


# ------------------------------------------------------------
# 3. Wronskian
# ------------------------------------------------------------

def wronskian(z):
    return (
        y1(z) * mp.diff(y2, z)
        - y2(z) * mp.diff(y1, z)
    )


def expected_wronskian(z):
    return -1 / z**4


# ------------------------------------------------------------
# 4. Test points
# ------------------------------------------------------------

test_points = [
    mp.mpf("1.2"),
    mp.mpf("1.5"),
    mp.mpf("2.0"),
    mp.mpf("3.0"),
    mp.mpf("5.0"),
    mp.mpf("10.0"),
    mp.mpf("20.0"),
]

max_residual_y1 = mp.mpf("0")
max_residual_y2 = mp.mpf("0")
max_wronskian_error = mp.mpf("0")

print("=" * 75)
print("HIGH-PRECISION VERIFICATION AT INFINITY")
print("=" * 75)
print(f"Working precision: {mp.mp.dps} decimal digits")
print(f"Tolerance: {mp.nstr(TOL, 8)}")

print("\nNumerical test results:")
print("-" * 75)

for z in test_points:

    r1 = abs(ode_residual(y1, z))
    r2 = abs(ode_residual(y2, z))

    w_error = abs(
        wronskian(z) - expected_wronskian(z)
    )

    max_residual_y1 = max(max_residual_y1, r1)
    max_residual_y2 = max(max_residual_y2, r2)
    max_wronskian_error = max(
        max_wronskian_error, w_error
    )

    print(f"\nz = {mp.nstr(z, 6)}")
    print(f"  |L[y1]|       = {mp.nstr(r1, 12)}")
    print(f"  |L[y2]|       = {mp.nstr(r2, 12)}")
    print(f"  Wronskian err = {mp.nstr(w_error, 12)}")


# ------------------------------------------------------------
# 5. Final assessment
# ------------------------------------------------------------

checks = {
    "First solution ODE residual": max_residual_y1 < TOL,
    "Second solution ODE residual": max_residual_y2 < TOL,
    "Wronskian identity": max_wronskian_error < TOL,
}

print("\n" + "=" * 75)
print("MAXIMUM ERRORS")
print("=" * 75)

print("Maximum residual y1:",
      mp.nstr(max_residual_y1, 15))
print("Maximum residual y2:",
      mp.nstr(max_residual_y2, 15))
print("Maximum Wronskian error:",
      mp.nstr(max_wronskian_error, 15))

print("\n" + "=" * 75)
print("VERIFICATION SUMMARY")
print("=" * 75)

for name, passed in checks.items():
    print(f"{name}: {'PASS' if passed else 'FAIL'}")

overall = all(checks.values())

print("\nOVERALL RESULT:",
      "PASS" if overall else "FAIL")
print("=" * 75)

if not overall:
    raise SystemExit("High-precision verification failed.")
