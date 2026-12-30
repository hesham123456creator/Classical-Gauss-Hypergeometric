import numpy as np
import matplotlib.pyplot as plt
import mpmath as mp

mp.mp.dps = 40

# Local variable x = 1 - z
x = np.linspace(0.001, 0.5, 600)

# First Frobenius solution
u_regular = x / (1 - x)**3

# Logarithmic solution, evaluated using the hypergeometric identity
u_logarithmic = np.array([
    float(mp.hyp2f1(1, 2, 4, 1 - xi) / 3)
    for xi in x
])

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].plot(x, u_regular, label=r"$u_{1,1}(x)$")
axes[0].plot(x, u_logarithmic, label=r"$u_{1,2}(x)$")
axes[0].set_xlabel(r"$x=1-z$")
axes[0].set_ylabel("Solution value")
axes[0].set_title("Frobenius solutions near $z=1$")
axes[0].grid(True, alpha=0.3)
axes[0].legend()

axes[1].plot(x, u_logarithmic, label=r"$u_{1,2}(x)$")
axes[1].axhline(1, linestyle="--", label=r"Limit $=1$")
axes[1].set_xlabel(r"$x=1-z$")
axes[1].set_ylabel("Solution value")
axes[1].set_title("Finite limit of the logarithmic solution")
axes[1].grid(True, alpha=0.3)
axes[1].legend()

fig.tight_layout()
fig.savefig(
    "figures/chapter8/frobenius_solutions_at_one.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
