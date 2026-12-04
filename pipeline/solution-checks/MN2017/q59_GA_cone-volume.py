# GATE 2017 GA Q59: cone volume V = (1/3) pi r^2 h, radius x 1.5
f = 1.5**2
print(f"volume factor = {f}, increase = {(f-1)*100:.1f} %")
print(f"mistakes: r^3 scaling -> {(1.5**3-1)*100:.1f} %; linear -> 50 %")
