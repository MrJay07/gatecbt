# GATE 2019 MN Q25: alkalinity as CaCO3 at pH ~ 7 (all bicarbonate)
HCO3 = 160.0          # mg/L
EW_HCO3 = 61.0        # 1 + 12 + 3*16 = 61 g/eq (charge 1)
EW_CaCO3 = 50.0       # 100/2 g/eq
alk = HCO3 * EW_CaCO3 / EW_HCO3
print(f"meq/L of HCO3- = {HCO3/EW_HCO3:.5f}")
print(f"alkalinity = 160 x 50/61 = {alk:.4f} mg/L as CaCO3 -> {alk:.2f}")
# with more precise atomic masses
alk2 = HCO3 * (100.087/2) / 61.017
print(f"with exact atomic masses: {alk2:.4f} mg/L")
# mistakes
print(f"mistake: using Ca2+ (hardness) 95 x 50/20 = {95*50/20.04:.2f} mg/L")
print(f"mistake: using molar mass 100/61 = {HCO3*100/61:.2f} mg/L")
