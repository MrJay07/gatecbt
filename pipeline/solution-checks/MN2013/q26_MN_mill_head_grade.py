# GATE 2013 MN Q26: mill-head grade of a shrinkage stope with ore loss and dilution
T, g_ore, g_w, loss, dil = 9000.0, 5.2, 1.4, 0.10, 0.20
ore = T * (1 - loss)
metal_ore = ore * g_ore
print(f"ore recovered = {ore:.0f} t, metal in it = {metal_ore:.0f} g")
# (a) dilution = waste / ore mined
w_a = dil * ore
g_a = (metal_ore + w_a*g_w) / (ore + w_a)
print(f"(a) waste = {w_a:.0f} t, total = {ore+w_a:.0f} t, metal = {metal_ore + w_a*g_w:.0f} g, head = {g_a:.4f} g/t")
# (b) dilution = waste / (ore + waste)
w_b = ore * dil / (1 - dil)
g_b = (metal_ore + w_b*g_w) / (ore + w_b)
print(f"(b) waste = {w_b:.0f} t, total = {ore+w_b:.0f} t, metal = {metal_ore + w_b*g_w:.0f} g, head = {g_b:.4f} g/t")
# (c) dilution taken on the in-situ tonnage
w_c = dil * T
g_c = (metal_ore + w_c*g_w) / (ore + w_c)
print(f"(c) waste = {w_c:.0f} t, head = {g_c:.4f} g/t")
# mistakes
print(f"waste at zero grade, (a): {metal_ore/(ore+w_a):.4f}")
print(f"grade x (1-loss)/(1+dil): {g_ore*(1-loss)/(1+dil):.4f}")
