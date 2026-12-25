"""
Plots for Chapter 4: Analytic Continuation and Local
Behavior near z = 1.
"""

import numpy as np
import matplotlib.pyplot as plt


def hypergeometric(x):
    z = 1 - x
    return (
        3 * (2 - z) / z**2
        + 6 * x * np.log(x) / z**3
    )


def derivative(x):
    return (
        -3 * (3 + x) / (1 - x)**3
        - 6 * ((1 + 2*x) * np.log(x) + 1 - x)
        / (1 - x)**4
    )


def plot_function_and_derivative():
    x = np.logspace(-6, -1, 500)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))

    axes[0].semilogx(x, hypergeometric(x), linewidth=2)
    axes[0].axhline(3, linestyle="--", label="Limit = 3")
    axes[0].set_xlabel("x = 1 - z")
    axes[0].set_ylabel("F(1 - x)")
    axes[0].set_title("Function near z = 1")
    axes[0].grid(True)
    axes[0].legend()

    axes[1].loglog(x, derivative(x), linewidth=2)
    axes[1].set_xlabel("x = 1 - z")
    axes[1].set_ylabel("F'(1 - x)")
    axes[1].set_title("Derivative divergence near z = 1")
    axes[1].grid(True)

    fig.tight_layout()
    fig.savefig(
        "figures/analytic_continuation_behavior.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close(fig)


def plot_corrected_asymptotic():
    import mpmath as mp

    mp.mp.dps = 100

    x_values = [
        mp.power(10, -k / 10)
        for k in range(30, 21, -1)
    ]

    x_values += [
        mp.power(10, -k)
        for k in range(2, 31)
    ]

    corrected_values = []

    for x in x_values:
        derivative_value = (
            -3 * (3 + x) / (1 - x)**3
            - 6 * ((1 + 2*x) * mp.log(x) + 1 - x)
            / (1 - x)**4
        )

        ratio = (
            derivative_value + 6 * mp.log(x) + 15
        ) / (x * mp.log(x))

        corrected_ratio = ratio + 48 / mp.log(x)

        corrected_values.append(float(corrected_ratio))

    x_plot = [float(x) for x in x_values]

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.semilogx(
        x_plot, corrected_values,
        marker="o", markersize=3,
        label="Corrected ratio"
    )
    ax.axhline(-36, linestyle="--", label="Limit = -36")

    ax.set_xlabel("x")
    ax.set_ylabel("Corrected ratio")
    ax.set_title("Sharp derivative asymptotic limit")
    ax.grid(True)
    ax.legend()

    fig.tight_layout()
    fig.savefig(
        "figures/derivative_asymptotic_limit.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close(fig)

    fig.tight_layout()
    fig.savefig(
        "figures/derivative_asymptotic_limit.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close(fig)


if __name__ == "__main__":
    plot_function_and_derivative()
    plot_corrected_asymptotic()
    print("Chapter 4 figures generated successfully.")
