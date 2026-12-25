import mpmath as mp


def hypergeometric_series_derivatives(a, b, c, z, tol=None, max_terms=10000):
    """
    Evaluate 2F1(a,b;c;z) and its first two derivatives
    directly from the defining power series.
    """
    if tol is None:
        tol = mp.eps

    y = mp.mpf("0")
    dy = mp.mpf("0")
    d2y = mp.mpf("0")

    term = mp.mpf("1")

    for n in range(max_terms):
        y += term

        if n >= 1:
            dy += n * term / z

        if n >= 2:
            d2y += n * (n - 1) * term / (z ** 2)

        next_term = (
            term
            * (a + n)
            * (b + n)
            * z
            / ((c + n) * (n + 1))
        )

        if abs(next_term) < tol:
            return y, dy, d2y, n + 1

        term = next_term

    raise RuntimeError("Series did not converge within max_terms.")


def differential_equation_residual(a, b, c, z):
    y, dy, d2y, terms = hypergeometric_series_derivatives(
        a, b, c, z
    )

    residual = (
        z * (1 - z) * d2y
        + (c - (a + b + 1) * z) * dy
        - a * b * y
    )

    return y, dy, d2y, residual, terms


def main():
    mp.mp.dps = 80

    a = mp.mpf("1")
    b = mp.mpf("2")
    c = mp.mpf("4")

    test_points = [
        mp.mpf("0.1"),
        mp.mpf("0.25"),
        mp.mpf("0.5"),
        mp.mpf("0.75"),
        mp.mpf("0.9"),
    ]

    print("GAUSS HYPERGEOMETRIC DIFFERENTIAL EQUATION")
    print("=" * 65)
    print(f"Precision: {mp.mp.dps} decimal digits")
    print(f"Parameters: a={a}, b={b}, c={c}")
    print()

    maximum_residual = mp.mpf("0")

    for z in test_points:
        y, dy, d2y, residual, terms = (
            differential_equation_residual(a, b, c, z)
        )

        absolute_residual = abs(residual)
        maximum_residual = max(
            maximum_residual, absolute_residual
        )

        print(f"z = {mp.nstr(z, 5)}")
        print(f"y(z)   = {mp.nstr(y, 50)}")
        print(f"y'(z)  = {mp.nstr(dy, 50)}")
        print(f"y''(z) = {mp.nstr(d2y, 50)}")
        print(f"Residual = {mp.nstr(residual, 15)}")
        print(f"Terms used = {terms}")
        print("-" * 65)

    print()
    print(f"Maximum absolute residual: "
          f"{mp.nstr(maximum_residual, 15)}")

    tolerance = mp.mpf("1e-70")

    if maximum_residual < tolerance:
        print("RESULT: PASS")
    else:
        print("RESULT: FAIL")


if __name__ == "__main__":
    main()
