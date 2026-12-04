# Q26 (MN2017): tangent to y = x^3 - x^2 + x - 1 at x = 1
f = lambda x: x**3 - x**2 + x - 1
df = lambda x: 3*x**2 - 2*x + 1
x0 = 1.0
y0, m = f(x0), df(x0)
c = y0 - m * x0
print(f"y(1) = {y0}, slope y'(1) = {m}")
print(f"tangent: y = {m}x + ({c})  -> y-intercept = {c}")
# numerical derivative check
hh = 1e-6
print(f"numerical slope = {(f(x0+hh)-f(x0-hh))/(2*hh):.6f}")
