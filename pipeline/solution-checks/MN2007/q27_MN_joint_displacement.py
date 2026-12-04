# GATE 2007 MN Q27: top displacement of a 10 cm jointed sample under 10 MPa
sigma = 10e6        # Pa
L = 0.10            # m, total intact rock length
E = 5e9             # Pa
kn = 50e9           # Pa/m
d_rock = sigma * L / E
d_joint = sigma / kn
print(f"rock: {d_rock*1000:.3f} mm, joint: {d_joint*1000:.3f} mm, total: {(d_rock+d_joint)*1000:.3f} mm")
