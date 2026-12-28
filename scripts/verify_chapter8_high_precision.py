import mpmath as mp

mp.mp.dps = 100

# Differential operator in the variable z
def Lz(y, z):
    return (
        z * (1 - z) * mp.diff(y, z, 2)
        + 4 * (1 - z) * mp.diff(y, z)
        - 2 * y(z)
    )

# Differential operator in the variable x = 1 - z
def Lx(u, x):
    return (
        x * (1 - x) * mp.diff(u, x, 2)
        - 4 * x * mp.diff(u, x)
        - 2 * u(x)
    )

# Frobenius solutions at z = 0
def y1(z):
    return mp.hyp2f1(1, 2, 4, z)

def y2(z):
    return (1 - z) / z**3

# Frobenius solutions at x = 0 (z = 1)
def u1(x):
    return x / (1 - x)**3

def u2(x):
    return (
        (1 + x) / (1 - x)**2
        + 2 * x * mp.log(x) / (1 - x)**3
    )

# Wronskian in the variable z
def Wz(f, g, z):
    return f(z) * mp.diff(g, z) - mp.diff(f, z) * g(z)

# Wronskian in the variable x
def Wx(f, g, x):
    return f(x) * mp.diff(g, x) - mp.diff(f, x) * g(x)

# Test points, avoiding the singular endpoints
points = [
    mp.mpf("0.1"),
    mp.mpf("0.25"),
    mp.mpf("0.5"),
    mp.mpf("0.75"),
    mp.mpf("0.9"),
]

print("CHAPTER 8 — HIGH-PRECISION VERIFICATION")
print("Working precision:", mp.mp.dps, "decimal digits")

print("\n1. DIFFERENTIAL EQUATION AT z = 0")
for z in points:
    r1 = Lz(y1, z)
    r2 = Lz(y2, z)
    print(f"z = {mp.nstr(z, 3)}")
    print("  Residual y1 =", mp.nstr(r1, 8))
    print("  Residual y2 =", mp.nstr(r2, 8))
print("\n2. WRONSKIAN AT z = 0")
for z in points:
    computed = Wz(y1, y2, z)
    exact = -3 / z**4
    error = computed - exact
    print(f"z = {mp.nstr(z, 3)}")
    print("  Wronskian error =", mp.nstr(error, 8))

print("\n3. DIFFERENTIAL EQUATION AT z = 1")
for x in points:
    r1 = Lx(u1, x)
    r2 = Lx(u2, x)
    print(f"x = {mp.nstr(x, 3)}")
    print("  Residual u1 =", mp.nstr(r1, 8))
    print("  Residual u2 =", mp.nstr(r2, 8))
print("\n4. WRONSKIAN AT z = 1")
for x in points:
    computed = Wx(u1, u2, x)
    exact = -1 / (1 - x)**4
    error = computed - exact
    print(f"x = {mp.nstr(x, 3)}")
    print("  Wronskian error =", mp.nstr(error, 8))

print("\n5. HYPERGEOMETRIC CONNECTION")
for x in points:
    z = 1 - x
    hyper_value = mp.hyp2f1(1, 2, 4, z)
    frobenius_value = 3 * u2(x)
    error = hyper_value - frobenius_value
    print(f"x = {mp.nstr(x, 3)}")
    print("  Connection error =", mp.nstr(error, 8))

print("\n6. FINAL ERROR SUMMARY")

errors = []

for z in points:
    errors.extend([
        abs(Lz(y1, z)),
        abs(Lz(y2, z)),
        abs(Wz(y1, y2, z) + 3 / z**4),
    ])

for x in points:
    errors.extend([
        abs(Lx(u1, x)),
        abs(Lx(u2, x)),
        abs(Wx(u1, u2, x) + 1 / (1 - x)**4),
        abs(mp.hyp2f1(1, 2, 4, 1 - x) - 3 * u2(x)),
    ])

max_error = max(errors)
tolerance = mp.mpf("1e-80")

print("Maximum absolute error =", mp.nstr(max_error, 12))
print("Tolerance             =", mp.nstr(tolerance, 5))

if max_error < tolerance:
    print("\nRESULT: ALL HIGH-PRECISION CHECKS PASSED")
else:
    print("\nRESULT: VERIFICATION FAILED")
