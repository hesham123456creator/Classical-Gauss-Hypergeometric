"""
High-precision verification of the Gauss hypergeometric
differential equation for the exact representation of
2F1(1, 2; 4; z).
"""

import mpmath as mp

mp.mp.dps = 100
TOL = mp.mpf("1e-70")


def y(z):
    return (
        3 * (2 - z) / z**2
        + 6 * (1 - z) * mp.log(1 - z) / z**3
    )


def ode_residual(z):
    first = mp.diff(y, z, 1)
    second = mp.diff(y, z, 2)

    return (
        z * (1 - z) * second
        + 4 * (1 - z) * first
        - 2 * y(z)
    )


def verify_ode():
    points = [
        mp.mpf("0.1"),
        mp.mpf("0.25"),
        mp.mpf("0.5"),
        mp.mpf("0.75"),
        mp.mpf("0.9"),
        mp.mpf("0.99"),
        mp.mpf("0.999"),
        mp.mpf("0.9999"),
        mp.mpf("0.99999"),
        mp.mpf("0.999999"),
    ]

    print("=" * 85)
    print("HIGH-PRECISION DIFFERENTIAL EQUATION VERIFICATION")
    print("=" * 85)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Tolerance: {mp.nstr(TOL)}")
    print()

    all_passed = True
    maximum_residual = mp.mpf("0")

    for z in points:
        residual = ode_residual(z)
        error = abs(residual)

        maximum_residual = max(maximum_residual, error)
        passed = error < TOL
        all_passed = all_passed and passed

        print(f"z = {mp.nstr(z, 12)}")
        print(f"Residual = {mp.nstr(residual, 12)}")
        print(f"Absolute residual = {mp.nstr(error, 12)}")
        print(f"Result = {'PASS' if passed else 'FAIL'}")
        print("-" * 85)

    print()
    print("Maximum absolute residual:", mp.nstr(maximum_residual, 12))
    print("OVERALL RESULT:", "PASS" if all_passed else "FAIL")

    return all_passed


if __name__ == "__main__":
    verify_ode()
