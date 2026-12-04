# GATE 2020 MN Q48: underground levelling with inverted (roof) staff readings
RL_A = 100.0
HI1 = RL_A + 2.0            # floor staff at A, BS 2.0
RL_B = HI1 + 1.1            # roof station, inverted staff (IS)
RL_C = HI1 + 1.2            # roof station, inverted staff (FS, change point)
HI2 = RL_C - 1.4            # inverted BS from second set-up
RL_D = HI2 - 1.3            # floor staff at D
print("HI1 =", HI1, "; RL B (roof) =", round(RL_B, 3), "; RL C (roof) =", round(RL_C, 3))
print("HI2 =", round(HI2, 3), "; RL D =", round(RL_D, 3), f"-> {RL_D:.1f}")
print("mistake, inverted readings treated as normal:", f"{RL_A + 2.0 - 1.2 + 1.4 - 1.3:.1f}")
