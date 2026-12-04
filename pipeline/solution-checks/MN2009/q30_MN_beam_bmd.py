# GATE 2009 MN Q30: simply supported beam, span 4 m, 5 kN at mid-span
P, L, a = 5.0, 4.0, 2.0
RB = P * a / L          # right pin
RA = P - RB             # left roller
print(f"RA = {RA} kN, RB = {RB} kN")
for x in (0, 1, 2, 3, 4):
    M = RA * x - (P * (x - a) if x > a else 0)
    print(f"x = {x} m: M = {M:.2f} kN.m")
print(f"Mmax = PL/4 = {P*L/4} kN.m; mistake PL/2 = {P*L/2}")
