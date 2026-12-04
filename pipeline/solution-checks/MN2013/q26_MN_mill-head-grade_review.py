# GATE 2013 MN Q26 (review) - mill-head grade of a shrinkage stope with ore loss and dilution
# Key 4.5 to 4.518. Search the usual conventions for the reading that reaches the key.
T, g_ore, g_w, loss, dil = 9000.0, 5.2, 1.4, 0.10, 0.20
KEY = (4.5, 4.518)

ore = T * (1 - loss)
metal_ore = ore * g_ore
print(f"ore recovered = {T:.0f} x (1 - {loss}) = {ore:.0f} t; metal = {ore:.0f} x {g_ore} = {metal_ore:.0f} g")

readings = {}
# (1) loss and dilution both quoted against the in-situ (planned) stope tonnage
w1 = dil * T
readings["both on in-situ tonnage (waste = 0.20 x 9000)"] = (w1, metal_ore + w1 * g_w, ore + w1)
# (2) dilution = waste / ore actually mined
w2 = dil * ore
readings["dilution on recovered ore (waste = 0.20 x 8100)"] = (w2, metal_ore + w2 * g_w, ore + w2)
# (3) dilution = waste / total mill feed
w3 = ore * dil / (1 - dil)
readings["dilution on mill feed (waste/(ore+waste) = 0.20)"] = (w3, metal_ore + w3 * g_w, ore + w3)
# (4) dilution = waste / total, total built on in-situ tonnage
w4 = T * dil / (1 - dil)
readings["waste/(in-situ + waste) = 0.20"] = (w4, metal_ore + w4 * g_w, ore + w4)
# (5) dilution on in-situ, waste barren
readings["in-situ basis, waste barren"] = (w1, metal_ore, ore + w1)

for name, (w, metal, tot) in readings.items():
    g = metal / tot
    tag = "IN KEY" if KEY[0] <= g <= KEY[1] else ""
    print(f"{name}: waste = {w:.0f} t, feed = {tot:.0f} t, metal = {metal:.0f} g, head = {g:.5f} g/t {tag}")

# the reading that reaches the key, step by step
feed = T * (1 - loss + dil)
metal = T * (1 - loss) * g_ore + T * dil * g_w
print(f"feed = 9000 x (1 - 0.10 + 0.20) = {feed:.0f} t")
print(f"metal = 8100 x 5.2 + 1800 x 1.4 = {T*(1-loss)*g_ore:.0f} + {T*dil*g_w:.0f} = {metal:.0f} g")
print(f"head grade = {metal:.0f}/{feed:.0f} = {metal/feed:.5f} -> {metal/feed:.2f} g/t")
# weighted-average check
print(f"check: (0.9 x 5.2 + 0.2 x 1.4)/1.1 = {(0.9*g_ore + 0.2*g_w)/1.1:.5f}")
print(f"mistake: grade x (1-loss)/(1+dil) = {g_ore*(1-loss)/(1+dil):.4f}")
