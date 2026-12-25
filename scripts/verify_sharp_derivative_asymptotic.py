"""
Verification of the sharper derivative asymptotic limit.

Limit:
(F'(1-x) + 6 log(x) + 15) / (x log(x)) -> -36.
"""

import mpmath as mp

mp.mp.dps = 100


def y(z):
    return (
        3 * (2 - z) / z**2
        + 6 * (1 - z) * mp.log(1 - z) / z**3
    )


def verify_sharp_limit():
    x_values = [
        mp.mpf("1e-2"),
        mp.mpf("1e-4"),
        mp.mpf("1e-6"),
        mp.mpf("1e-10"),
        mp.mpf("1e-15"),
        mp.mpf("1e-20"),
        mp.mpf("1e-30"),
    ]

    print("=" * 90)
    print("SHARP DERIVATIVE ASYMPTOTIC VERIFICATION")
    print("=" * 90)
    print("Predicted limit: -36")
    print()

    for x in x_values:
        z = 1 - x
        derivative = mp.diff(y, z)

        ratio = (
            derivative + 6 * mp.log(x) + 15
        ) / (x * mp.log(x))

        print(f"x = {mp.nstr(x, 8)}")
        print(f"Ratio = {mp.nstr(ratio, 40)}")
        print(f"Distance from -36 = {mp.nstr(abs(ratio + 36), 12)}")
        print("-" * 90)


if __name__ == "__main__":
    verify_sharp_limit()
