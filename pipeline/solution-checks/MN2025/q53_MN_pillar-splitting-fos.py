# GATE 2025 MN Q53 - reduction in pillar safety factor after splitting (Bieniawski + tributary area)
c2c, g, h = 35.0, 5.0, 3.0
w1 = c2c - g                     # 30 m solid pillar
w2 = (w1 - g) / 2                # 12.5 m stooks (one 5 m split each way)
def Sp(w): return 0.64 + 0.36 * w / h       # x S1
A_trib = c2c**2
s1 = A_trib / w1**2               # x gamma H (load concentration)
s2 = A_trib / (4 * w2**2)
F1 = Sp(w1) / s1
F2 = Sp(w2) / s2
print("pillar width =", w1, " stook width =", w2)
print("strength before =", Sp(w1), "S1 ; after =", Sp(w2), "S1")
print("stress before =", round(s1, 5), "gH ; after =", round(s2, 5), "gH")
print("F before =", round(F1, 5), " F after =", round(F2, 5), " (x S1/gH)")
red = (F1 - F2) / F1 * 100
print("reduction (%) =", round(red, 4))
# mistakes
print("mistake: strength only, stress unchanged:", round((Sp(w1) - Sp(w2)) / Sp(w1) * 100, 4))
print("mistake: stook width 15 m (no split loss):", round((F1 - Sp(15) / (A_trib / (4 * 15**2))) / F1 * 100, 4))
print("mistake: reporting F2/F1 x 100:", round(F2 / F1 * 100, 4))
