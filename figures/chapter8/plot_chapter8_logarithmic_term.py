import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.001, 0.5, 600)

log_term = 2 * x * np.log(x) / (1 - x)**3

fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(x, log_term, label=r"$2x\ln(x)/(1-x)^3$")
ax.axhline(0, linestyle="--", linewidth=1)

ax.set_xlabel(r"$x=1-z$")
ax.set_ylabel("Logarithmic contribution")
ax.set_title("Logarithmic term near the singular point $x=0$")
ax.grid(True, alpha=0.3)
ax.legend()

fig.tight_layout()
fig.savefig(
    "figures/chapter8/logarithmic_contribution_at_one.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
