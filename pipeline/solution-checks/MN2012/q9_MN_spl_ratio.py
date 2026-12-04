# GATE 2012 MN Q9: sound pressure ratio for a 20 dB difference
L1, L2 = 80, 60
p_ratio = 10 ** ((L1 - L2) / 20)
I_ratio = 10 ** ((L1 - L2) / 10)
print(f"pressure ratio = {p_ratio:.1f}, intensity ratio = {I_ratio:.1f}, level ratio = {L1/L2:.3f}")
