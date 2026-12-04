# GATE 2013 MN Q19: trolley (80 kg, mu_k = 0.04) pulled by hanging 10 kg block
g = 9.81
m1, m2, mu = 80.0, 10.0, 0.04
drive = m2 * g
fric = mu * m1 * g
a = (drive - fric) / (m1 + m2)
print(f"driving force = {drive:.3f} N, friction = {fric:.3f} N")
print(f"a = {drive - fric:.3f}/{m1+m2:.0f} = {a:.4f} m/s^2")
print(f"no friction: {drive/(m1+m2):.4f}")
print(f"hanging-mass inertia ignored: {drive/m1:.4f}")
print(f"(m2 g - friction)/m2 ... {(drive)/(m2+mu*m1):.4f}")
