# GATE 2009 MN Q25: sump volume, inflow 4t L/min, outflow 250 L/min, V0 = 250 kL, t = 180 min
V0 = 250_000.0  # L
T = 180.0       # min
inflow = 4 * T ** 2 / 2       # integral of 4t dt
outflow = 250 * T
V = V0 + inflow - outflow
print(f"inflow = {inflow:.0f} L, outflow = {outflow:.0f} L, V(180) = {V:.0f} L = {V/1000:.1f} kL")
tmin = 250 / 4
Vmin = V0 + 2 * tmin ** 2 - 250 * tmin
print(f"lowest level at t = {tmin} min: {Vmin/1000:.2f} kL (sump never empties)")
# common slip: inflow rate taken at its final value 4*180 L/min for the whole period
print(f"inflow at constant 720 L/min: {(V0 + 4*T*T - 250*T)/1000:.1f} kL")
