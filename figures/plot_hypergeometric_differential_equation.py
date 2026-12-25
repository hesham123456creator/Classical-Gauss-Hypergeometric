import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


def main():
    mp.mp.dps = 80

    a = mp.mpf("1")
    b = mp.mpf("2")
    c = mp.mpf("4")

    z_values = [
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
        residual_values.append(float(abs(residual)))

    z_plot = [float(z) for z in z_values]

    fig, axes = plt.subplots(
        2, 2, figsize=(13, 9)
    )

    fig.suptitle(
        r"Gauss Hypergeometric Differential Equation"
        "\n"
        r"$a=1,\ b=2,\ c=4$",
        fontsize=15
    )

    axes[0, 0].plot(z_plot, y_values)
    axes[0, 0].set_title(
        r"$y(z)={}_2F_1(1,2;4;z)$"
    )
    axes[0, 0].set_xlabel(r"$z$")
    axes[0, 0].set_ylabel(r"$y(z)$")
    axes[0, 0].grid(True)

    axes[0, 1].plot(z_plot, dy_values)
    axes[0, 1].set_title(r"First derivative $y'(z)$")
    axes[0, 1].set_xlabel(r"$z$")
    axes[0, 1].set_ylabel(r"$y'(z)$")
    axes[0, 1].grid(True)

    axes[1, 0].plot(z_plot, d2y_values)
    axes[1, 0].set_title(r"Second derivative $y''(z)$")
    axes[1, 0].set_xlabel(r"$z$")
    axes[1, 0].set_ylabel(r"$y''(z)$")
    axes[1, 0].grid(True)

    axes[1, 1].scatter(
        z_plot,
        residual_values,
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

    print(f"Figure saved successfully: {output_file}")
    print(
        "Maximum plotted residual:",
        mp.nstr(max(map(mp.mpf, residual_values)), 12)
    )

    plt.show()


if __name__ == "__main__":
    main()
