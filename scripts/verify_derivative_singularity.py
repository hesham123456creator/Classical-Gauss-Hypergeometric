"""
High-precision verification of the derivative behavior
of 2F1(1, 2; 4; z) as z approaches 1 from below.
"""

import mpmath as mp

mp.mp.dps = 100


def y(z):
    return (
        3 * (2 - z) / z**2
        + 6 * (1 - z) * mp.log(1 - z) / z**3
    )


def verify_derivative_behavior():
    x_values = [
        mp.mpf("1e-2"),
        mp.mpf("1e-4"),
        mp.mpf("1e-6"),
        mp.mpf("1e-10"),
        mp.mpf("1e-15"),
        mp.mpf("1e-20"),
        mp.mpf("1e-30"),
    ]

    print("=" * 95)
    print("DERIVATIVE SINGULARITY VERIFICATION")
    print("=" * 95)
    print(f"Working precision: {mp.mp.dps} decimal digits")
    print()
    print("Predicted asymptotic behavior:")
    print("F'(1-x) = -6 log(x) - 15 + O(x |log(x)|)")
    print()

    for x in x_values:
        z = 1 - x

        derivative = mp.diff(y, z)
        asymptotic = -6 * mp.log(x) - 15
        difference = derivative - asymptotic

        print(f"x = {mp.nstr(x, 8)}")
        print(f"F'(1-x)             = {mp.nstr(derivative, 35)}")
        print(f"-6 log(x) - 15     = {mp.nstr(asymptotic, 35)}")
        print(f"Difference          = {mp.nstr(difference, 12)}")
        print("-" * 95)


if __name__ == "__main__":
    verify_derivative_behavior()
