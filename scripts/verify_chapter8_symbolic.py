import sympy as sp

# Symbols
z, x = sp.symbols("z x", positive=True)

# --------------------------------------------------
# Differential operators
# --------------------------------------------------

def Lz(y):
    return sp.simplify(
        z * (1 - z) * sp.diff(y, z, 2)
        + 4 * (1 - z) * sp.diff(y, z)
        - 2 * y
    )


def Lx(u):
    return sp.simplify(
        x * (1 - x) * sp.diff(u, x, 2)
        - 4 * x * sp.diff(u, x)
        - 2 * u
    )


# --------------------------------------------------
# Solutions at z = 0
# --------------------------------------------------

y1_zero = sp.hyper([1, 2], [4], z)
y2_zero = (1 - z) / z**3

W_zero = sp.simplify(
    y1_zero * sp.diff(y2_zero, z)
    - sp.diff(y1_zero, z) * y2_zero
)

print("VERIFICATION AT z = 0")
print("Residual L[y1] =", sp.simplify(Lz(y1_zero)))
print("Residual L[y2] =", sp.simplify(Lz(y2_zero)))
print("Wronskian      =", W_zero)
print("Wronskian error =", sp.simplify(W_zero + 3 / z**4))

# --------------------------------------------------
# Solutions at x = 0 (corresponding to z = 1)
# --------------------------------------------------

u1 = x / (1 - x)**3
u2 = (1 + x) / (1 - x)**2 + 2 * x * sp.log(x) / (1 - x)**3

W_one = sp.simplify(
    u1 * sp.diff(u2, x) - sp.diff(u1, x) * u2
)

print("\nVERIFICATION AT z = 1")
print("Residual L[u1] =", sp.simplify(Lx(u1)))
print("Residual L[u2] =", sp.simplify(Lx(u2)))
print("Wronskian      =", W_one)
print("Wronskian error =", sp.simplify(W_one + 1 / (1 - x)**4))

# --------------------------------------------------
# Hypergeometric identity
# --------------------------------------------------

F = 3 * (1 + x) / (1 - x)**2 + 6 * x * sp.log(x) / (1 - x)**3

print("\nHYPERGEOMETRIC CONNECTION")
print("F - 3*u2 =", sp.simplify(F - 3 * u2))

# --------------------------------------------------
# Final result
# --------------------------------------------------

checks = [
    sp.simplify(Lz(y1_zero)) == 0,
    sp.simplify(Lz(y2_zero)) == 0,
    sp.simplify(Lx(u1)) == 0,
    sp.simplify(Lx(u2)) == 0,
    sp.simplify(W_zero + 3 / z**4) == 0,
    sp.simplify(W_one + 1 / (1 - x)**4) == 0,
    sp.simplify(F - 3 * u2) == 0,
]

print("\nRESULT:", "ALL CHECKS PASSED" if all(checks) else "FAIL")
