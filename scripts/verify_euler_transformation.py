import mpmath as mp


def hypergeometric_series(a, b, c, z):
    """Evaluate 2F1 using arbitrary-precision arithmetic."""

    a, b, c, z = map(mp.mpf, (a, b, c, z))

    term = mp.mpf(1)
    total = term

    for n in range(10000):
        term *= (
            (a + n) * (b + n)
            / ((c + n) * (n + 1))
        ) * z

        total += term

        if abs(term) < mp.eps * abs(total):
            return total, n + 1

    raise RuntimeError(
        "The hypergeometric series did not converge "
        "within 10000 iterations."
    )


def main():
    mp.mp.dps = 80

    a, b, c = 1, 2, 4
    z = mp.mpf(1) / 2

    lhs, n_lhs = hypergeometric_series(a, b, c, z)

    transformed, n_rhs = hypergeometric_series(
        c - a, c - b, c, z
    )

    rhs = (1 - z) ** (c - a - b) * transformed

    residual = abs(lhs - rhs)

    print("EULER TRANSFORMATION VERIFICATION")
    print("=" * 55)
    print("Precision:", mp.mp.dps)
    print("LHS =", mp.nstr(lhs, 75))
    print("RHS =", mp.nstr(rhs, 75))
    print("Absolute residual =", mp.nstr(residual, 15))
    print("LHS iterations:", n_lhs)
    print("RHS iterations:", n_rhs)

    print(
        "RESULT:",
        "PASS" if residual < mp.mpf("1e-75") else "FAIL"
    )


if __name__ == "__main__":
    main()
