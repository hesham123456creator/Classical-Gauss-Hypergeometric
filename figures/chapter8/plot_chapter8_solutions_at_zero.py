import numpy as np
import matplotlib.pyplot as plt

# Domain: exclude z = 0 because the second solution is singular there.
z = np.linspace(0.05, 0.95, 1000)

# Regular Frobenius solution:
# 2F1(1,2;4;z) = sum_{n=0}^\infty 6 z^n / ((n+2)(n+3))
y_regular = np.zeros_like(z)

for n in range(500):
    y_regular += 6 * z**n / ((n + 2) * (n + 3))

# Singular Frobenius solution:
y_singular = (1 - z) / z**3

fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

axes[0].plot(z, y_regular, linewidth=2.2,
             label=r'$y_{0,1}(z)={}_2F_1(1,2;4;z)$')
axes[0].set_title('Regular Frobenius solution')
axes[0].set_xlabel(r'$z$')
axes[0].set_ylabel(r'$y_{0,1}(z)$')
axes[0].grid(True, alpha=0.3)
axes[0].legend()

axes[1].plot(z, y_singular, linewidth=2.2,
             label=r'$y_{0,2}(z)=(1-z)/z^3$')
axes[1].set_title('Singular Frobenius solution')
axes[1].set_xlabel(r'$z$')
axes[1].set_ylabel(r'$y_{0,2}(z)$')
axes[1].grid(True, alpha=0.3)
axes[1].set_yscale('log')
axes[1].legend()

fig.suptitle('Frobenius solutions of the Gauss equation near $z=0$',
             fontsize=14)
fig.tight_layout()

fig.savefig(
    'figures/chapter8/frobenius_solutions_at_zero.png',
    dpi=300,
    bbox_inches='tight'
)

plt.show()
