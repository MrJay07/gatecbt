# GATE 2011 MN Q45 - firing time for 20 series detonators
n, r, I, E = 20, 2.0, 1.25, 0.250
R = n * r
P = I**2 * R
print("R =", R, "ohm;  P = I^2 R =", P, "W;  t = E/P =", 1000 * E / P, "ms")
print("wrong: E/(V I) with V=IR same; E/(I R) =", 1000 * E / (I * R), "ms; one detonator only:", 1000 * E / (I**2 * r), "ms")
