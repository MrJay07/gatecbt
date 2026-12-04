# GATE 2020 MN Q47: powder factor of a development round
W, H, depth, pull = 6.0, 5.0, 3.5, 0.9
holes, trim = 72, 30
q_other, q_trim = 3.5, 1.8
vol = W*H*depth*pull
charge = (holes - trim)*q_other + trim*q_trim
PF = vol/charge
print("volume =", vol, "m3; charge =", charge, "kg; PF =", round(PF, 5), f"-> {PF:.2f}")
print("mistake, no pull factor:", f"{W*H*depth/charge:.2f}", "; all 72 holes at 3.5 kg:", f"{vol/(holes*q_other):.2f}",
      "; kg/m3:", f"{charge/vol:.2f}")
