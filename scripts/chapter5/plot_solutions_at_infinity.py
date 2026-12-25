import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path


# Output directory
OUTPUT_DIR = Path("figures/chapter5")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# Independent solutions for a=1, b=2, c=4
def y1(z):
    return (z - 1) / z**3


def y2(z):
    return -1 / z + 2 / z**2 - (
        2 * (z - 1) * np.log(z - 1) / z**3
    )


def wronskian_exact(z):
    return -1 / z**4


# Real domain: z > 1
z = np.linspace(1.01, 20.0, 2000)

u1 = y1(z)
u2 = y2(z)
W = wronskian_exact(z)


# --------------------------------------------------
# Figure 1: Both independent solutions
# --------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(z, u1, label=r"$y_1(z)=(z-1)/z^3$", linewidth=2)
ax.plot(z, u2, label=r"$y_2(z)=-1/z+2/z^2"
                     r"-2(z-1)\ln(z-1)/z^3$", linewidth=2)

ax.set_title("Fundamental Solutions at Infinity")
ax.set_xlabel(r"$z$")
ax.set_ylabel("Solution value")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()

fig.savefig(
    OUTPUT_DIR / "solutions_at_infinity.png",
    dpi=300
)
plt.close(fig)


# --------------------------------------------------
# Figure 2: Asymptotic behavior
# --------------------------------------------------
z_large = np.linspace(5.0, 100.0, 2000)

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(
    z_large,
    z_large**2 * y1(z_large),
    label=r"$z^2 y_1(z)$",
    linewidth=2
)

ax.plot(
    z_large,
    z_large * y2(z_large),
    label=r"$z y_2(z)$",
    linewidth=2
)

ax.axhline(1, linestyle="--", linewidth=1.5,
           label=r"Limit of $z^2y_1(z)$")

ax.axhline(-1, linestyle=":", linewidth=1.5,
           label=r"Limit of $zy_2(z)$")

ax.set_title("Asymptotic Behavior as $z\\to\\infty$")
ax.set_xlabel(r"$z$")
ax.set_ylabel("Scaled solution")
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()

fig.savefig(
    OUTPUT_DIR / "asymptotic_behavior_at_infinity.png",
    dpi=300
)
plt.close(fig)


# --------------------------------------------------
# Figure 3: Numerical Wronskian verification
# --------------------------------------------------

# Evaluate the analytical derivatives numerically
dy1_dz = (3 - 2*z) / z**4

dy2_dz = (
    1 / z**2
    - 6 / z**3
    + (4*z - 6) * np.log(z - 1) / z**4
)

# Numerical Wronskian
W_numerical = u1 * dy2_dz - dy1_dz * u2

# Theoretical Wronskian
W_theoretical = -1 / z**4

# Plot numerical and theoretical magnitudes
fig, ax = plt.subplots(figsize=(10, 6))

ax.loglog(
    z,
    np.abs(W_numerical),
    label="Numerically computed |W(z)|",
    linewidth=2
)

ax.loglog(
    z,
    np.abs(W_theoretical),
    linestyle="--",
    label=r"Theoretical $1/z^4$",
    linewidth=1.5
)

ax.set_title("Numerical Verification of the Wronskian")
ax.set_xlabel(r"$z$")
ax.set_ylabel(r"$|W(y_1,y_2)|$")
ax.grid(True, which="both", alpha=0.3)
ax.legend()
fig.tight_layout()

fig.savefig(
    OUTPUT_DIR / "wronskian_at_infinity.png",
    dpi=300
)
plt.close(fig)

# Numerical error
absolute_error = np.abs(W_numerical - W_theoretical)

print("\nWRONSKIAN NUMERICAL VERIFICATION")
print(f"Maximum absolute error: {np.max(absolute_error):.6e}")
print(f"Mean absolute error:    {np.mean(absolute_error):.6e}")

print("GRAPH GENERATION: PASS")
print(f"Output directory: {OUTPUT_DIR.resolve()}")

for filename in [
    "solutions_at_infinity.png",
    "asymptotic_behavior_at_infinity.png",
    "wronskian_at_infinity.png",
]:
    print(f"Created: {filename}")
