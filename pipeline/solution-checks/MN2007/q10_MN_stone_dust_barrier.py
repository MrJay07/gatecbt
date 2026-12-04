# GATE 2007 MN Q10: stone dust in a heavy (secondary) barrier, 4.0 m x 3.0 m roadway
A = 4.0 * 3.0
print("cross-section A =", A, "m^2")
for name, rate in [("light/primary 110 kg/m^2", 110), ("heavy/secondary 390 kg/m^2", 390)]:
    print(name, "->", rate * A, "kg")
for opt in (1320, 4680, 5200, 6600):
    print("option", opt, "kg ->", round(opt / A, 1), "kg per m^2")
