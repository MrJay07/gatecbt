# GATE 2023 MN Q21: Jacobian d(x,y)/d(r,theta) for x = r cos(theta), y = r sin(theta)
import math

def J(r, t, h=1e-6):
    x = lambda r, t: r * math.cos(t)
    y = lambda r, t: r * math.sin(t)
    xr = (x(r + h, t) - x(r - h, t)) / (2 * h)
    xt = (x(r, t + h) - x(r, t - h)) / (2 * h)
    yr = (y(r + h, t) - y(r - h, t)) / (2 * h)
    yt = (y(r, t + h) - y(r, t - h)) / (2 * h)
    return xr * yt - xt * yr

for r, t in [(2.0, 0.3), (5.0, 1.2), (0.7, 2.5)]:
    print(f"r = {r}, theta = {t}: numerical J = {J(r, t):.6f}, r = {r}, r^2 = {r*r:.4f}, "
          f"r^2 sin cos = {r*r*math.sin(t)*math.cos(t):.4f}, tan = {math.tan(t):.4f}")
