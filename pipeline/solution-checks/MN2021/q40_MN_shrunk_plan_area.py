# GATE 2021 MN Q40 - true area from a shrunk plan
A_meas, sf = 802.0, 9.8 / 10.0          # cm2, shrinkage factor
A_plan = A_meas / sf**2                  # cm2 on the unshrunk plan
scale_m_per_cm = 1000 / 100              # 1 cm on plan = 10 m
A_true = A_plan * scale_m_per_cm**2
print("corrected plan area = %.4f cm2" % A_plan)
print("true area = %.2f m2 -> %d" % (A_true, round(A_true)))
print("mistakes: linear correction %.0f ; no correction %.0f ; wrong direction %.0f" %
      (A_meas / sf * 100, A_meas * 100, A_meas * sf**2 * 100))
