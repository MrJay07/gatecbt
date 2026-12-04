# Q4 (MN2017): lim x->inf ((x^2+2x-1)/(2x^2-3x-2))^((2x+1)/(2x-1))
def f(x):
    base = (x**2 + 2*x - 1) / (2*x**2 - 3*x - 2)
    expo = (2*x + 1) / (2*x - 1)
    return base, expo, base**expo
for x in (1e2, 1e4, 1e6, 1e8):
    b, e, v = f(x)
    print(f"x={x:.0e}: base={b:.8f}, exponent={e:.8f}, value={v:.8f}")
print("limit = (1/2)^1 =", 0.5**1)
