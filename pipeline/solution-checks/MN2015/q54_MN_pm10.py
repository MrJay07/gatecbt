# GATE 2015 MN Q54: PM10 concentration from a high-volume sampler
w1, w2 = 2.3125, 2.6996      # g
Q, hours = 1.2, 24           # m3/min, h
mass_ug = (w2 - w1) * 1e6
vol = Q * hours * 60
print("dust mass, ug =", round(mass_ug, 3))
print("air volume, m3 =", vol)
print("PM10, ug/m3 =", round(mass_ug / vol, 4))
print("mistake - flow taken per hour (1.2*24 m3):", round(mass_ug / (Q * hours), 4))
print("same value in mg/m3:", round(mass_ug / vol / 1000, 4))
