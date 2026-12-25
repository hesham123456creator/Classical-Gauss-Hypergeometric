"""
Improved visualisation of the Frobenius solutions.

Equation:
    z(1-z)y'' + 4(1-z)y' - 2y = 0

Solutions:
    y1(z) = 2F1(1, 2; 4; z)
    y2(z) = (1-z)/z^3

Wronskian:
    W(z) = -3/z^4
"""

import os

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------------------------
# 1. Precision and plotting interval
# ---------------------------------------------------------

mp.mp.dps = 80

z_values = np.linspace(0.1, 0.9, 300)

y1_values = []
y2_values = []
wronskian_values = []
theoretical_wronskian_values = []
wronskian_errors = []


# ---------------------------------------------------------
# 2. Define the solutions
# ---------------------------------------------------------

def y1(z):
    return mp.hyp2f1(1, 2, 4, z)


def y2(z):
    return (1 - z) / z**3


# ---------------------------------------------------------
# 3. Evaluate solutions and Wronskian
# ---------------------------------------------------------

for z_float in z_values:

    z = mp.mpf(str(z_float))

    f1 = y1(z)
    f2 = y2(z)

    f1_prime = mp.diff(y1, z)
    f2_prime = mp.diff(y2, z)

    W = f1 * f2_prime - f2 * f1_prime
    W_exact = -3 / z**4

    error = abs(W - W_exact)

    y1_values.append(float(f1))
    y2_values.append(float(f2))
    wronskian_values.append(float(W))
    theoretical_wronskian_values.append(float(W_exact))

    # Avoid zero on the logarithmic error plot.
    wronskian_errors.append(
        float(max(error, mp.mpf("1e-80")))
    )


# ---------------------------------------------------------
# 4. Create output directory
# ---------------------------------------------------------

output_dir = "figures"
os.makedirs(output_dir, exist_ok=True)


# ---------------------------------------------------------
# 5. Figure 1: Separate solution panels
# ---------------------------------------------------------

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

axes[0].plot(z_values, y1_values, linewidth=2)

axes[0].set_title(
    r"First solution: $y_1(z)={}_2F_1(1,2;4;z)$"
)

axes[0].set_xlabel(r"$z$")
axes[0].set_ylabel(r"$y_1(z)$")
axes[0].grid(True, alpha=0.3)

axes[1].plot(
    z_values,
    y2_values,
    linestyle="--",
    linewidth=2,
)

axes[1].set_title(
    r"Second solution: $y_2(z)=\frac{1-z}{z^3}$"
)

axes[1].set_xlabel(r"$z$")
axes[1].set_ylabel(r"$y_2(z)$")
axes[1].grid(True, alpha=0.3)

fig.suptitle(
    "The Two Independent Frobenius Solutions",
    fontsize=15,
)

fig.tight_layout()

fig.savefig(
    os.path.join(output_dir, "frobenius_solutions.png"),
    dpi=300,
    bbox_inches="tight",
)

plt.close(fig)


# ---------------------------------------------------------
# 6. Figure 2: Wronskian on logarithmic scale
# ---------------------------------------------------------

fig, ax = plt.subplots(figsize=(10, 6))

ax.semilogy(
    z_values,
    np.abs(wronskian_values),
    linewidth=2,
    label=r"Numerical $|W(z)|$",
)

ax.semilogy(
    z_values,
    np.abs(theoretical_wronskian_values),
    linestyle="--",
    linewidth=2,
    label=r"Theoretical $3/z^4$",
)

ax.set_xlabel(r"$z$")
ax.set_ylabel(r"$|W(z)|$")
ax.set_title("Wronskian Verification: Logarithmic Scale")

ax.grid(True, which="both", alpha=0.3)
ax.legend()

fig.tight_layout()

fig.savefig(
    os.path.join(output_dir, "frobenius_wronskian.png"),
    dpi=300,
    bbox_inches="tight",
)

plt.close(fig)


# ---------------------------------------------------------
# 7. Figure 3: Absolute Wronskian error
# ---------------------------------------------------------

fig, ax = plt.subplots(figsize=(10, 6))

ax.semilogy(
    z_values,
    wronskian_errors,
    linewidth=1.8,
    label="Absolute Wronskian error",
)

ax.set_xlabel(r"$z$")
ax.set_ylabel(r"$|W_{\mathrm{num}}-W_{\mathrm{exact}}|$")
ax.set_title("Absolute Error in the Wronskian Verification")

ax.grid(True, which="both", alpha=0.3)
ax.legend()

fig.tight_layout()

fig.savefig(
    os.path.join(output_dir, "frobenius_wronskian_error.png"),
    dpi=300,
    bbox_inches="tight",
)

plt.close(fig)


# ---------------------------------------------------------
# 8. Final report
# ---------------------------------------------------------

print("=" * 68)
print("IMPROVED FROBENIUS VISUALISATIONS")
print("=" * 68)

print("Precision:", mp.mp.dps, "decimal digits")
print("Interval: [0.1, 0.9]")
print("Number of points:", len(z_values))

print("\nGenerated figures:")

print("figures/frobenius_solutions.png")
print("figures/frobenius_wronskian.png")
print("figures/frobenius_wronskian_error.png")

print("\nGRAPH GENERATION: PASS")
print("=" * 68)
