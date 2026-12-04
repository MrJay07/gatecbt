# GATE 2011 MN Q41 - Graham's ratio
CO2, CH4, O2, N2, CO = 0.40, 1.17, 19.92, 78.49, 0.02
print("sum of gases =", round(CO2 + CH4 + O2 + N2 + CO, 2))
for k in (0.265, 20.93 / 79.04):
    defic = k * N2 - O2
    print(f"k = {k:.4f}: O2 deficiency = {defic:.5f} %, GR = {100*CO/defic:.4f} %")
print("wrong: CO/O2*100 =", round(100 * CO / O2, 4), "; 20.93-19.92 deficiency ->", round(100 * CO / (20.93 - O2), 4))
for gr in (5.6, 4.8, 3.0):
    print(f"GR {gr} would need O2 deficiency = {100*CO/gr:.4f} %")
