# GATE 2019 MN Q46: weight percent of sand in slurry, SG slurry 1.45, SG solids 2.6
Gm, Gs = 1.45, 2.6
Cv = (Gm - 1) / (Gs - 1)
Cw = Cv * Gs / Gm
Cw2 = (1 - 1/Gm) / (1 - 1/Gs)
print(f"volume fraction Cv = {Cv:.6f}")
print(f"weight fraction Cw = Cv*Gs/Gm = {Cw:.6f} -> {Cw*100:.2f} %")
print(f"check: (1 - 1/Gm)/(1 - 1/Gs) = {Cw2:.6f}")
print(f"mistake: volume percent reported: {Cv*100:.2f} %")
print(f"mistake: Gm/Gs ratio: {Gm/Gs*100:.2f} %")
