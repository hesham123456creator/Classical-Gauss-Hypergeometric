import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


def main():
    mp.mp.dps = 80

    a = mp.mpf(1)
    b = mp.mpf(2)
    c = mp.mpf(4)

    z_values = np.linspace(0.01, 0.90, 180)

    lhs_values = []
    rhs1_values = []
    rhs2_values = []
    residual1_values = []
    residual2_values = []

    plotting_floor = mp.mpf("1e-85")

    for z_float in z_values:
        z = mp.mpf(str(z_float))
        w = z / (z - 1)

        lhs = mp.hyp2f1(a, b, c, z)

        rhs1 = (1 - z) ** (-a) * mp.hyp2f1(
            a, c - b, c, w
        )

        rhs2 = (1 - z) ** (-b) * mp.hyp2f1(
            c - a, b, c, w
        )

        lhs_values.append(float(lhs))
        rhs1_values.append(float(rhs1))
        rhs2_values.append(float(rhs2))

        residual1 = abs(lhs - rhs1)
        residual2 = abs(lhs - rhs2)

        residual1_values.append(
            float(max(residual1, plotting_floor))
        )
        residual2_values.append(
            float(max(residual2, plotting_floor))
        )

    fig, axes = plt.subplots(2, 1, figsize=(10, 9))

    # Upper panel: compare the three function evaluations.
    axes[0].plot(
        z_values, lhs_values,
        label=r"$\,{}_2F_1(1,2;4;z)$",
        linewidth=2.5
    )
    axes[0].plot(
        z_values, rhs1_values,
        "--",
        label="First Pfaff transformation",
        linewidth=2
    )
    axes[0].plot(
        z_values, rhs2_values,
        ":",
        label="Companion Pfaff transformation",
        linewidth=2.5
    )

    axes[0].set_title("Numerical Verification of Pfaff's Transformations")
    axes[0].set_xlabel("$z$")
    axes[0].set_ylabel("Function value")
    axes[0].grid(True, alpha=0.3)
    axes[0].legend()

    # Lower panel: absolute residuals.
    axes[1].semilogy(
        z_values, residual1_values,
        label="First transformation residual",
        linewidth=2
    )
    axes[1].semilogy(
        z_values, residual2_values,
        "--",
        label="Companion transformation residual",
        linewidth=2
    )

    axes[1].axhline(
        float(plotting_floor),
        color="gray",
        linestyle=":",
        label=r"Plotting floor: $10^{-85}$"
    )

    axes[1].set_xlabel("$z$")
    axes[1].set_ylabel("Absolute residual")
    axes[1].grid(True, which="both", alpha=0.3)
    axes[1].legend()

    fig.tight_layout()

    output_file = "figures/pfaff_transformation_verification.png"
    fig.savefig(output_file, dpi=300, bbox_inches="tight")

    print("Graph saved to:", output_file)
    print("Working precision:", mp.mp.dps, "decimal digits")
    print("Plotting floor: 1e-85")
    print("The plotting floor represents residuals below that level.")

    plt.show()


if __name__ == "__main__":
    main()
