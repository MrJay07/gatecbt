# GATE 2019 MN Q48: tributary-area pillar stress for 6 square pillars (25 m) with 5 m galleries
gamma = 25e3      # N/m^3
H = 300.0         # m
w, b = 25.0, 5.0  # pillar width, gallery width (m)
S = 15e6          # pillar strength, Pa
sv = gamma * H
zone = (3*(w + b)) * (2*(w + b))     # zone boundary at mid-gallery all round
pillars = 6 * w * w
sp = sv * zone / pillars
FS = S / sp
print(f"vertical stress = {sv/1e6:.3f} MPa")
print(f"zone = {3*(w+b):.0f} x {2*(w+b):.0f} = {zone:.0f} m^2 ; pillar area = {pillars:.0f} m^2 ; extraction = {1-pillars/zone:.4f}")
print(f"pillar stress = {sp/1e6:.4f} MPa ; FS = {FS:.5f} -> {FS:.2f}")
print(f"per pillar check: 7.5 x 30^2/25^2 = {7.5*900/625:.4f} MPa")
# mistakes
z2 = (3*w + 2*b) * (2*w + b)
print(f"mistake: zone to pillar edges only ({z2:.0f} m^2): FS = {S/(sv*z2/pillars):.4f}")
print(f"mistake: no area correction (sv only): FS = {S/sv:.4f}")
z3 = (3*w + 4*b) * (2*w + 3*b)
print(f"mistake: full galleries all round ({z3:.0f} m^2): FS = {S/(sv*z3/pillars):.4f}")
