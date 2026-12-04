# GATE 2018 MN Q26: 4 y y' + 9 x = 0. For F = x^2/a + y^2/b = c, implicit dy/dx = -(b x)/(a y),
# so 4 y y' + 9 x = x (9 - 4 b / a). The option satisfies the ODE when 4 b / a = 9.
opts = {'A': (81, 16), 'B': (16, 81), 'C': (9, 4), 'D': (4, 9)}
for k, (a, b) in opts.items():
    print(k, "a =", a, "b =", b, " residual coefficient 9 - 4b/a =", round(9 - 4*b/a, 6))
# numeric spot check for D: point on x^2/4 + y^2/9 = 1 at x = 1
import math
x = 1.0; y = math.sqrt(9*(1 - x*x/4))
h = 1e-6
y2 = math.sqrt(9*(1 - (x+h)**2/4))
yp = (y2 - y)/h
print("D numeric: 4 y y' + 9 x =", round(4*y*yp + 9*x, 4))
