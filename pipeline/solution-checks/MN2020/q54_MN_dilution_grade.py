# GATE 2020 MN Q54: diluted grade for a vertical stope block
L, H, w_ore, w_mine = 60.0, 40.0, 1.5, 2.0
tf_ore, tf_waste, g = 3.0, 2.5, 0.10
ore = L*H*w_ore*tf_ore
waste = L*H*(w_mine - w_ore)*tf_waste
metal = ore*g
grade = metal/(ore + waste)
print("ore =", ore, "t; waste =", waste, "t; metal =", metal, "t")
print("diluted grade =", round(100*grade, 5), "% ->", f"{100*grade:.2f}")
print("dilution (waste/ore) =", round(100*waste/ore, 3), "%")
print("mistake, volume ratio only:", f"{100*g*w_ore/w_mine:.2f}", "; waste at ore density:", f"{100*ore*g/(L*H*w_mine*tf_ore):.2f}")
