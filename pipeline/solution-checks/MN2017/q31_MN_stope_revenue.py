# Q31 (MN2017): revenue from 100 000 t of mined (diluted) ore
mined = 100000.0      # t, measured run-of-mine from the stope
dil = 0.20
rec = 0.90
g = 0.0065            # in-situ grade
price = 400.0         # Rs per kg Cu
crore = 1e7
# Reading 1: dilution = waste/(ore+waste)
ore1 = mined * (1 - dil)
cu1 = ore1 * g        # t Cu
rev1 = cu1 * 1000 * price / crore
print(f"[waste/(ore+waste)] ore in ROM = {ore1:.0f} t, Cu = {cu1:.2f} t, revenue = Rs {rev1:.4f} crore")
print(f"   diluted grade = {g*(1-dil)*100:.4f} %")
print(f"   in-situ ore originally in stope = {ore1/rec:.1f} t (recovery only fixes this)")
# Reading 2: dilution = waste/ore
ore2 = mined / (1 + dil)
cu2 = ore2 * g
rev2 = cu2 * 1000 * price / crore
print(f"[waste/ore]          ore in ROM = {ore2:.1f} t, Cu = {cu2:.3f} t, revenue = Rs {rev2:.4f} crore")
# Other readings / mistakes
rev3 = mined * rec * g * 1000 * price / crore
print(f"100 000 t taken as in-situ stope ore x 90% recovery: Rs {rev3:.4f} crore")
rev4 = mined * rec * (1 - dil) * g * 1000 * price / crore
print(f"applying both 0.9 and 0.8 to 100 000 t: Rs {rev4:.4f} crore")
rev5 = mined * g * 1000 * price / crore
print(f"ignoring dilution and recovery: Rs {rev5:.4f} crore")
