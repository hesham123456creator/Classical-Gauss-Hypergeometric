
import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


def main():
    mp.mp.dps = 80

    a = mp.mpf("1")
    b = mp.mpf("2")
    c = mp.mpf("4")

    # Include the origin explicitly.
    z_values = [mp.mpf("0")] + [
        mp.mpf(str(z))
        for z in np.linspace(0.01, 0.9, 150)
    ]

    y_values = []
    dy_values = []
    d2y_values = []
    residual_values = []

    for z in z_values:
        y = mp.hyp2f1(a, b, c, z)

        dy = (
            a * b / c
            * mp.hyp2f1(a + 1, b + 1, c + 1, z)
        )

        d2y = (
            a * b * (a + 1) * (b + 1)
            / (c * (c + 1))
            * mp.hyp2f1(
                a + 2, b + 2, c + 2, z
            )
        )

        residual = (
            z * (1 - z) * d2y
            + (c - (a + b + 1) * z) * dy
            - a * b * y
        )

        y_values.append(float(y))
        dy_values.append(float(dy))
        d2y_values.append(float(d2y))
        residual_values.append(abs(residual))

    z_plot = [float(z) for z in z_values]

    # Exact initial values.
    y0 = mp.mpf("1")
    dy0 = a * b / c
    d2y0 = (
        a * (a + 1) * b * (b + 1)
        / (c * (c + 1))
    )

    residual0 = mp.mpf("0")

    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    fig.suptitle(
        r"Gauss Hypergeometric Differential Equation"
        "\n"
        r"$a=1,\ b=2,\ c=4$",
        fontsize=15
    )

    # Panel 1: Function.
    axes[0, 0].plot(z_plot, y_values)
    axes[0, 0].scatter([0], [float(y0)], zorder=5)

    axes[0, 0].set_title(
        r"$y(z)={}_2F_1(1,2;4;z)$"
    )
    axes[0, 0].set_xlabel(r"$z$")
    axes[0, 0].set_ylabel(r"$y(z)$")
    axes[0, 0].grid(True)

    axes[0, 0].annotate(
        r"$y(0)=1$",
        xy=(0, float(y0)),
        xytext=(0.12, 1.02),
        arrowprops=dict(arrowstyle="->"),
        fontsize=10
    )

    # Panel 2: First derivative.
    axes[0, 1].plot(z_plot, dy_values)
    axes[0, 1].scatter([0], [float(dy0)], zorder=5)

    axes[0, 1].set_title(r"First derivative $y'(z)$")
    axes[0, 1].set_xlabel(r"$z$")
    axes[0, 1].set_ylabel(r"$y'(z)$")
    axes[0, 1].grid(True)

    # Panel 3: Second derivative.
    axes[1, 0].plot(z_plot, d2y_values)
    axes[1, 0].scatter([0], [float(d2y0)], zorder=5)

    axes[1, 0].set_title(r"Second derivative $y''(z)$")
    axes[1, 0].set_xlabel(r"$z$")
    axes[1, 0].set_ylabel(r"$y''(z)$")
    axes[1, 0].grid(True)

    # Initial values annotation.
    initial_text = (
        r"$y(0)=1$" "\n"
        r"$y'(0)=\frac{1}{2}$" "\n"
        r"$y''(0)=\frac{3}{5}$"
    )

    axes[1, 0].text(
        0.04, 0.96,
        initial_text,
        transform=axes[1, 0].transAxes,
        verticalalignment="top",
        bbox=dict(boxstyle="round", facecolor="white", alpha=0.85),
        fontsize=11
    )

    # Panel 4: Residual.
    # Exclude z=0 because log(0) is undefined.
    nonzero_indices = [
        i for i, z in enumerate(z_values) if z != 0
    ]

    z_residual = [
        z_plot[i] for i in nonzero_indices
    ]

    residual_plot = [
        float(residual_values[i])
        for i in nonzero_indices
    ]

    axes[1, 1].scatter(
        z_residual,
        residual_plot,
        s=12,
        label="Computed residual"
    )

    axes[1, 1].axhline(
        1e-70,
        linestyle="--",
        linewidth=1.5,
        label=r"Tolerance $10^{-70}$"
    )

    axes[1, 1].set_yscale("log")
    axes[1, 1].set_ylim(1e-82, 1e-69)

    axes[1, 1].set_title(
        "Absolute differential-equation residual"
    )
    axes[1, 1].set_xlabel(r"$z$")
    axes[1, 1].set_ylabel("Absolute residual")
    axes[1, 1].legend()
    axes[1, 1].grid(True, which="both")

    axes[1, 1].text(
        0.04, 0.08,
        r"At $z=0$: residual $=0$ (exact)",
        transform=axes[1, 1].transAxes,
        fontsize=10,
        bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
    )

    plt.tight_layout()

    output_file = (
        "figures/"
        "hypergeometric_differential_equation.png"
    )

    plt.savefig(
        output_file,
        dpi=300,
        bbox_inches="tight"
    )

    maximum_residual = max(residual_values)

    print(f"Figure saved successfully: {output_file}")
    print("Initial values:")
    print(f"y(0)   = {mp.nstr(y0, 15)}")
    print(f"y'(0)  = {mp.nstr(dy0, 15)}")
    print(f"y''(0) = {mp.nstr(d2y0, 15)}")
    print(f"Residual at z=0: {mp.nstr(residual0, 5)}")
    print(
        "Maximum plotted residual:",
        mp.nstr(maximum_residual, 12)
    )

    plt.show()


if __name__ == "__main__":
    main()
