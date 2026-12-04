# GATE 2018 MN Q49: area with a tape 10 cm short
L, l_true, A_meas = 20.0, 19.9, 5000.0
A_true = A_meas * (l_true / L)**2
print("factor =", (l_true/L)**2, " true area =", round(A_true, 4), "m2")
print("mistake opposite sign:", round(A_meas*(20.1/L)**2, 4), " mistake linear:", round(A_meas*l_true/L, 4))
