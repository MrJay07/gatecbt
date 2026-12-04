# GATE 2015 MN Q39: flying height for a given photo scale
f = 0.210      # m
S = 1 / 20000
h = 500.0      # ground elevation above MSL, m
H_above_ground = f / S
H = H_above_ground + h
print("height above ground, m =", H_above_ground)
print("flying height above MSL, m =", H)
print("mistake - subtracting ground elevation:", H_above_ground - h)
