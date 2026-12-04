# Q35: air quantity to keep return-air O2 >= 19 % (CMR 2017)
n, q = 50, 2.5e-3          # workers, m^3/min O2 each
O_in, O_min = 0.2095, 0.19
consumption = n * q
Q = consumption / (O_in - O_min)
print("total O2 consumed =", consumption, "m^3/min")
print("Q = 0.125/(0.2095-0.19) =", round(Q, 4), "->", f"{Q:.2f}")
print("using 20 % limit by mistake:", round(consumption / (O_in - 0.20), 2))
print("using 0.19 of reduced return volume:", round((consumption - O_min * consumption) / (O_in - O_min), 2))
