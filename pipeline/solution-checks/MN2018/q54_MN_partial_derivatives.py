# GATE 2018 MN Q54: f = (3+x)(4+y), fx + fy at (2,1)
f = lambda x, y: (3+x)*(4+y)
x, y = 2.0, 1.0
fx_exact, fy_exact = 4 + y, 3 + x
h = 1e-6
fx = (f(x+h, y) - f(x-h, y))/(2*h); fy = (f(x, y+h) - f(x, y-h))/(2*h)
print("fx = 4+y =", fx_exact, " fy = 3+x =", fy_exact, " sum =", fx_exact + fy_exact)
print("numeric fx, fy:", round(fx, 6), round(fy, 6))
print("mistake f(2,1) =", f(x, y))
print("mistake product fx*fy =", fx_exact*fy_exact)
