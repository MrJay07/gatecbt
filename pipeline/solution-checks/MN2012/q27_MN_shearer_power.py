# GATE 2012 MN Q27: shearer power from specific energy
SE = 800       # kJ/m^3
sg = 1.2       # t/m^3
Q = 700        # t/h
eta = 0.65
V = Q / sg                  # m^3/h
Pcut = SE * V / 3600        # kW
Pel = Pcut / eta
print(f"volume rate = {V:.3f} m^3/h")
print(f"cutting power = {Pcut:.3f} kW")
print(f"electrical power = {Pel:.2f} kW")
print(f"mistakes: x eta -> {Pcut*eta:.2f} kW; mass not volume -> {SE*Q/3600/eta:.2f} kW; x sg -> {SE*Q*sg/3600/eta:.2f} kW")
