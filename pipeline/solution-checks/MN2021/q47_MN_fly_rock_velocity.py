# GATE 2021 MN Q47 - minimum fly-rock velocity to clear the pit toe
from math import tan, radians, sqrt
h, b, beta, n_faces, n_berms = 6.0, 8.0, 80.0, 3, 2
g, th = 10.0, 45.0
face_proj = h / tan(radians(beta))
X = n_faces * face_proj + n_berms * b
Y = n_faces * h            # drop to pit bottom
# y = x tan(th) - g x^2 / (2 v^2 cos^2 th) = -Y
v2 = g * X**2 / (2 * (sqrt(0.5))**2 * (X * tan(radians(th)) + Y))
v = sqrt(v2)
print("face projection = %.5f m, X = %.5f m, drop Y = %.1f m" % (face_proj, X, Y))
print("v = %.4f m/s" % v)
t = X / (v * (sqrt(0.5)))
print("check: flight time %.4f s, y at landing = %.4f m" % (t, v * sqrt(0.5) * t - 0.5 * g * t**2))
X16 = n_berms * b
print("mistake (face projections ignored): %.2f" % sqrt(g * X16**2 / (X16 + Y)))
print("mistake (level range formula v^2/g = X): %.2f" % sqrt(g * X))
