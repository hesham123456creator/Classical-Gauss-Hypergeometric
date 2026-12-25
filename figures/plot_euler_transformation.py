import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


def main():
    mp.mp.dps = 80

    a, b, c = 1, 2, 4

    z_values = np.linspace(0, 0.9, 100)

    lhs_values = []
    rhs_values = []
    errors = []

    for z_float in z_values:
        z = mp.mpf(str(z_float))

        lhs = mp.hyp2f1(a, b, c, z)
        rhs = (1 - z) ** (c - a - b) * mp.hyp2f1(
            c - a, c - b, c, z
        )

        lhs_values.append(float(lhs))
        rhs_values.append(float(rhs))
        errors.append(float(abs(lhs - rhs)))

    fig, axes = plt.subplots(
        2, 1, figsize=(10, 8),
        sharex=True,
        gridspec_kw={"height_ratios": [3, 1]}
    )

    axes[0].plot(
        z_values, lhs_values,
        label=r"$F(z)={}_2F_1(1,2;4;z)$",
        linewidth=2
    )

    axes[0].plot(
        z_values, rhs_values,
        "--",
        label=r"$G(z)=(1-z){}_2F_1(3,2;4;z)$",
        linewidth=2
    )

    axes[0].set_ylabel("Function value")
    axes[0].set_title(
        "Numerical Verification of Euler's Transformation"
    )
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)

    axes[1].semilogy(
        z_values, errors,
        linewidth=1.8
    )

    axes[1].set_xlabel(r"$z$")
    axes[1].set_ylabel("Absolute error")
    axes[1].grid(True, alpha=0.3)

    fig.tight_layout()

    plt.savefig(
        "figures/euler_transformation_verification.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    print("Figure saved successfully.")
    print("Maximum absolute error:",
          mp.nstr(max(map(mp.mpf, errors)), 8))


if __name__ == "__main__":
    main()
