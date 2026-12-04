# Q27 (MN2017): largest rectangle under y = 12 - x^2 with base on x axis
import math
A = lambda x: 2 * x * (12 - x**2)
x_opt = math.sqrt(24 / 6)          # dA/dx = 24 - 6x^2 = 0
print(f"x* = {x_opt:.4f}, height = {12 - x_opt**2:.4f}, width = {2*x_opt:.4f}")
print(f"A_max = {A(x_opt):.4f}")
# brute-force check
best = max((A(k/10000), k/10000) for k in range(1, 34641))
print(f"grid search: A = {best[0]:.4f} at x = {best[1]:.4f}")
print(f"mistake (half rectangle x(12-x^2)) = {A(x_opt)/2:.4f}")
