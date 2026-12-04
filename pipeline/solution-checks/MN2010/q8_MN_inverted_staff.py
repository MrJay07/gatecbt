# GATE 2010 MN Q8: RL of a station with an inverted staff reading
RL_BM, BS, FS_inv = 100.0, 1.45, 2.23
HI = RL_BM + BS
print("HI =", round(HI, 2))
print("RL (inverted staff, HI + reading) =", round(HI + FS_inv, 2))
print("RL if treated as normal staff (HI - reading) =", round(HI - FS_inv, 2))
print("RL_BM + FS - BS =", round(RL_BM + FS_inv - BS, 2), "; RL_BM + BS + FS + BS =", round(HI + FS_inv + BS, 2))
