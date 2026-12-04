# GATE 2019 MN Q25 (review): alkalinity as CaCO3 from HCO3- = 160 mg/L at pH ~ 7
hco3 = 160.0
ew_hco3, ew_caco3 = 61.0, 50.0                 # usual rounded equivalent weights
meq = hco3 / ew_hco3
alk = meq * ew_caco3
print(f"HCO3- = {hco3}/{ew_hco3} = {meq:.4f} meq/L")
print(f"alkalinity = {meq:.4f} x {ew_caco3} = {alk:.4f} mg/L as CaCO3 -> {alk:.2f}")
# precise atomic masses: H 1.008, C 12.011, O 15.999, Ca 40.078
ew_hco3_p = 1.008 + 12.011 + 3 * 15.999
ew_caco3_p = (40.078 + 12.011 + 3 * 15.999) / 2
alk_p = hco3 / ew_hco3_p * ew_caco3_p
print(f"precise: EW HCO3 = {ew_hco3_p:.3f}, EW CaCO3 = {ew_caco3_p:.3f} -> {alk_p:.4f} -> {alk_p:.2f} (key 131.10 to 131.20)")
print(f"mistake Ca2+ as CaCO3: 95 x 50/20 = {95 * 50 / 20:.2f}")
print(f"mistake molar mass 100: 160 x 100/61 = {160 * 100 / 61:.2f}")
