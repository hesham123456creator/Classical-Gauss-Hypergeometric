"""
High-precision verification of the exact representation

2F1(1, 2; 4; z) =
    3(2-z)/z^2 + 6(1-z)log(1-z)/z^3

The verification focuses on the behavior near z = 1.
"""

import mpmath as mp


mp.mp.dps = 100
TOL = mp.mpf("1e-80")


def hypergeometric_value(z):
    """Direct evaluation of the Gauss hypergeometric function."""
    return mp.hyp2f1(1, 2, 4, z)


def exact_value(z):
    """Evaluation using the derived elementary representation."""
    return (
        3 * (2 - z) / z**2
        + 6 * (1 - z) * mp.log(1 - z) / z**3
    )


def absolute_error(reference, approximation):
    return abs(reference - approximation)


def relative_error(reference, approximation):
    return abs(reference - approximation) / abs(reference)


def verify_exact_representation():
    """Compare both representations at points approaching z = 1."""

    x_values = [
        mp.mpf("1e-1"),
        mp.mpf("1e-2"),
        mp.mpf("1e-3"),
        mp.mpf("1e-5"),
        mp.mpf("1e-10"),
        mp.mpf("1e-20"),
    ]

    print("=" * 100)
    print("HIGH-PRECISION VERIFICATION: EXACT REPRESENTATION")
    print("=" * 100)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print(f"Tolerance: {mp.nstr(TOL, 8)}")
    print()

    all_passed = True

    for x in x_values:
        z = 1 - x

        reference = hypergeometric_value(z)
        approximation = exact_value(z)

        abs_err = absolute_error(reference, approximation)
        rel_err = relative_error(reference, approximation)

        passed = abs_err < TOL
        all_passed = all_passed and passed

        print(f"x = 1-z = {mp.nstr(x, 8)}")
        print(f"z                 = {mp.nstr(z, 30)}")
        print(f"Hypergeometric    = {mp.nstr(reference, 50)}")
        print(f"Exact expression  = {mp.nstr(approximation, 50)}")
        print(f"Absolute error    = {mp.nstr(abs_err, 8)}")
        print(f"Relative error    = {mp.nstr(rel_err, 8)}")
        print(f"Result            = {'PASS' if passed else 'FAIL'}")
        print("-" * 100)

    print()
    print("OVERALL RESULT:", "PASS" if all_passed else "FAIL")

    return all_passed


def verify_limit_at_one():
    """Check convergence to the limiting value 3."""

    print()
    print("=" * 100)
    print("LIMIT VERIFICATION AS z APPROACHES 1")
    print("=" * 100)

    for exponent in [2, 4, 6, 8, 10, 20, 30]:
        x = mp.power(10, -exponent)
        z = 1 - x

        value = hypergeometric_value(z)
        error = abs(value - 3)

        print(
            f"1-z = 1e-{exponent:<2} | "
            f"F(z) = {mp.nstr(value, 35)} | "
            f"|F(z)-3| = {mp.nstr(error, 8)}"
        )


if __name__ == "__main__":
    verify_exact_representation()
    verify_limit_at_one()
