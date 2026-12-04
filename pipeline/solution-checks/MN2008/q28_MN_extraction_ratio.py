# GATE 2008 MN Q28: maximum extraction ratio by tributary-area theory
gamma, z = 24.5e-3, 300.0          # MN/m^3, m
sp = 15.50                         # MPa pillar (strata) strength
sv = gamma * z
for F in [1.0, 1.4, 1.5]:
    e = 1 - F * sv / sp
    print(f"F = {F}: e = 1 - F*sv/sp = 1 - {F}*{sv:.2f}/{sp} = {e:.4f} -> {100*e:.1f} %")
# pillar width for square pillars with 6 m openings at F = 1 (not needed for e)
r = (sv / sp)**0.5                 # w/(w+B)
w = 6 * r / (1 - r)
print(f"square-pillar width for 6 m bords = {w:.2f} m")
