"""Verify the corrected derivative asymptotic limit analytically."""

import mpmath as mp

mp.mp.dps = 100


def exact_derivative(x):
    return (
        -3 * (3 + x) / (1 - x)**3
        -6 * ((1 + 2*x) * mp.log(x) + 1 - x) / (1 - x)**4
    )


def verify():
    values = [
        mp.mpf("1e-4"),
        mp.mpf("1e-6"),
        mp.mpf("1e-10"),
        mp.mpf("1e-15"),
        mp.mpf("1e-20"),
        mp.mpf("1e-30"),
        mp.mpf("1e-40"),
        mp.mpf("1e-50"),
    ]

    print("=" * 90)
    print("CORRECTED DERIVATIVE LIMIT: EXACT DERIVATIVE")
    print("Predicted limit: -36")
    print("=" * 90)

    for x in values:
        derivative = exact_derivative(x)

        ratio = (
            derivative + 6 * mp.log(x) + 15
        ) / (x * mp.log(x))

        corrected_ratio = ratio + 48 / mp.log(x)

        print(f"x = {mp.nstr(x, 8)}")
        print(f"Original ratio  = {mp.nstr(ratio, 35)}")
        print(f"Corrected ratio = {mp.nstr(corrected_ratio, 35)}")
        print(f"Distance from -36 = {mp.nstr(abs(corrected_ratio + 36), 10)}")
        print("-" * 90)


if __name__ == "__main__":
    verify()
