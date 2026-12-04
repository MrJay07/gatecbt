# Q52: lifting power of a UAV at uniform velocity
m = 2.0 + 1.2
v = 100 / 10
P = m * 9.81 * v
print("total mass =", m, "kg; v =", v, "m/s; P =", round(P, 3), "W =", round(P / 1000, 5), "kW ->", f"{P/1000:.2f}")
print("payload only:", round(2 * 9.81 * v / 1000, 4), "kW")
