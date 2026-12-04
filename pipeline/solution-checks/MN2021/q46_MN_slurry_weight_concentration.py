# GATE 2021 MN Q46 - volume to weight concentration of sand slurry
Cv, Gs = 0.35, 2.6
Cw = Cv * Gs / (Cv * Gs + (1 - Cv) * 1.0)
print("mass of sand per unit slurry volume = %.3f, water = %.3f" % (Cv * Gs, 1 - Cv))
print("Cw = %.1f %%" % (100 * Cw))
print("mistake Cv*Gs = %.1f %%" % (100 * Cv * Gs))
