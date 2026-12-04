# GATE 2016 MN Q3: which multiple of int x^3 dx equals x^4 + C ?
# int x^3 dx = x^4/4 + C, so k * x^4/4 = x^4  ->  k = 4. Numeric check of int_0^b x^3 dx by Simpson's rule.
def simpson(f, a, b, n=1000):
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3
for b in (1.0, 2.0, 3.0):
    I = simpson(lambda x: x**3, 0, b)
    print(f"b={b}: int_0^b x^3 dx = {I:.6f}, b^4 = {b**4:.6f}, 4*I = {4*I:.6f}, 3*I = {3*I:.6f}, I/4 = {I/4:.6f}")
