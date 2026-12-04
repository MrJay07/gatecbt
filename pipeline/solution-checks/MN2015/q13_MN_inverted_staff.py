# GATE 2015 MN Q13: BS on floor BM RL 100.00 = 3.25 m; inverted staff on roof station = 1.25 m
RL_BM, BS, inv = 100.00, 3.25, 1.25
HI = RL_BM + BS
print("height of instrument =", f"{HI:.2f}")
print("RL roof station = HI + inverted reading =", f"{HI + inv:.2f}")
print("mistake (treating it as a normal FS):", f"{HI - inv:.2f}")
print("mistake (BS subtracted):", f"{RL_BM - BS + inv:.2f}")
