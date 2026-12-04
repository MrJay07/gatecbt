# GATE 2015 MN Q56: s'' = 2t, s(0)=0, v(0)=3
v = lambda t: t ** 2 + 3
s = lambda t: t ** 3 / 3 + 3 * t
print("v(3) =", v(3), " s(3) =", s(3))
# numerical check
dt, t, x, vel = 1e-5, 0.0, 0.0, 3.0
while t < 3 - 1e-12:
    a = 2 * (t + dt / 2)
    x += vel * dt + 0.5 * a * dt * dt
    vel += a * dt
    t += dt
print("numerical s(3) =", round(x, 5))
print("mistake - ignoring v0: s =", 3 ** 3 / 3, "; mistake - using a=2 constant: s =", 3 * 3 + 3 ** 2)
