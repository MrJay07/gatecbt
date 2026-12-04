# GATE 2024 MN Q52: bisection on f(x)=x^3-2x^2+3x-1 in [0,1]
f = lambda x: x**3 - 2*x**2 + 3*x - 1
a, b = 0.0, 1.0
print(f"f(0) = {f(a)}, f(1) = {f(b)}")
for it in (1, 2, 3):
    m = (a + b) / 2
    fm = f(m)
    print(f"iteration {it}: x = {m}, f(x) = {fm:.6f}")
    if f(a) * fm < 0:
        b = m
    else:
        a = m
    print(f"   new interval [{a}, {b}], midpoint {(a+b)/2}")
# true root
lo, hi = 0.0, 1.0
for _ in range(60):
    m = (lo + hi) / 2
    if f(lo) * f(m) <= 0: hi = m
    else: lo = m
print(f"true root = {lo:.6f}")
