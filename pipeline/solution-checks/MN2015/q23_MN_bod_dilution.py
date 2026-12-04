# GATE 2015 MN Q23: 5 ml sample in 300 ml bottle; DO 9.0 -> 7.0 mg/l
V_s, V_b, DOi, DOf = 5.0, 300.0, 9.0, 7.0
P = V_s / V_b
print("dilution fraction P =", f"{P:.5f}", " dilution factor =", V_b / V_s)
print("BOD =", (DOi - DOf) / P, "mg/l")
print("mistake (no dilution):", DOi - DOf, " mistake (x300 bottle volume):", (DOi - DOf) * 300)
