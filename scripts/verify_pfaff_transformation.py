import mpmath as mp


def hypergeometric_series(a, b, c, z):
    """Evaluate 2F1 by its defining power series."""

    term = mp.mpf(1)
    total = term

    for n in range(10000):
        term *= (
            (a + n) * (b + n)
            / ((c + n) * (n + 1))
        ) * z

        total += term

        if abs(term) < mp.eps * abs(total):
            return total

    raise RuntimeError("Defining series did not converge.")


def euler_integral_2f1(a, b, c, z):
    """Evaluate 2F1 through Euler's integral representation."""

    prefactor = mp.gamma(c) / (
        mp.gamma(b) * mp.gamma(c - b)
    )

    integrand = lambda t: (
        t ** (b - 1)
        * (1 - t) ** (c - b - 1)
        * (1 - z * t) ** (-a)
    )

    return prefactor * mp.quad(integrand, [0, 1])


def main():
    mp.mp.dps = 80

    a = mp.mpf(1)
    b = mp.mpf(2)
    c = mp.mpf(4)
    z = mp.mpf(1) / 2

    w = z / (z - 1)
    tolerance = mp.mpf("1e-75")

    # Three independent evaluations of the original function.
    lhs_integral = euler_integral_2f1(a, b, c, z)
    lhs_series = hypergeometric_series(a, b, c, z)
    lhs_mpmath = mp.hyp2f1(a, b, c, z)

    # First Pfaff transformation.
    transformed1 = mp.hyp2f1(a, c - b, c, w)
    rhs1 = (1 - z) ** (-a) * transformed1

    # Companion Pfaff transformation.
    # Analytic continuation is used at w = -1.
    transformed2 = mp.hyp2f1(c - a, b, c, w)
    rhs2 = (1 - z) ** (-b) * transformed2

    crosscheck1 = abs(lhs_integral - lhs_series)
    crosscheck2 = abs(lhs_series - lhs_mpmath)
    residual1 = abs(lhs_integral - rhs1)
    residual2 = abs(lhs_integral - rhs2)

    print("PFAFF TRANSFORMATIONS: HIGH-PRECISION VERIFICATION")
    print("=" * 68)
    print("Working precision:", mp.mp.dps, "decimal digits")
    print("Parameters: a=1, b=2, c=4, z=1/2")
    print("Transformed argument:", mp.nstr(w, 10))

    print("\nINDEPENDENT REFERENCE EVALUATIONS")
    print("Euler integral =", mp.nstr(lhs_integral, 75))
    print("Defining series =", mp.nstr(lhs_series, 75))
    print("mpmath hyp2f1   =", mp.nstr(lhs_mpmath, 75))

    print("\nREFERENCE CROSS-CHECKS")
    print("Integral vs series =", mp.nstr(crosscheck1, 15))
    print("Series vs hyp2f1   =", mp.nstr(crosscheck2, 15))

    print("\nFIRST PFAFF TRANSFORMATION")
    print("Transformed function =", mp.nstr(transformed1, 75))
    print("RHS =", mp.nstr(rhs1, 75))
    print("Absolute residual =", mp.nstr(residual1, 15))
    print("RESULT:", "PASS" if residual1 < tolerance else "FAIL")

    print("\nCOMPANION PFAFF TRANSFORMATION")
    print("Transformed function =", mp.nstr(transformed2, 75))
    print("RHS =", mp.nstr(rhs2, 75))
    print("Absolute residual =", mp.nstr(residual2, 15))
    print("RESULT:", "PASS" if residual2 < tolerance else "FAIL")

    checks = [
        crosscheck1 < tolerance,
        crosscheck2 < tolerance,
        residual1 < tolerance,
        residual2 < tolerance,
    ]

    print("\nOVERALL RESULT:")
    print("PASS" if all(checks) else "FAIL")


if __name__ == "__main__":
    main()
