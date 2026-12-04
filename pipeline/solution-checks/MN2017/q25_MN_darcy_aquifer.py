# Q25 (MN2017): Darcy flow through a confined aquifer Q = K i A
K = 50.0            # m/day
dh, L = 2.0, 500.0  # m
b, w = 20.0, 30.0   # thickness, width (m)
i = dh / L
A = b * w
Q = K * i * A
print(f"i = 2/500 = {i}")
print(f"A = 20 x 30 = {A} m^2")
print(f"Q = 50 x {i} x {A} = {Q:.2f} m^3/day")
print(f"mistake: A = thickness only (per m width x 20) -> {K*i*b:.2f}; width only -> {K*i*w:.2f}")
print(f"option A: per metre width K*i*20 = {K*i*20:.1f}")
print(f"option B: gradient 2/5000 -> {K*(2/5000)*A:.1f}")
print(f"option C: needs area = {40/(K*i):.1f} m^2")
