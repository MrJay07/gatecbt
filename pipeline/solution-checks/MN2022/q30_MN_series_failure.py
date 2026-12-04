# GATE 2022 MN Q30: accident if either component fails (series logic), independent failures
p1, p2 = 0.2, 0.1
P_acc = 1 - (1 - p1) * (1 - p2)
print("P(accident) = 1 - (0.8)(0.9) =", round(P_acc, 4))
print("check p1 + p2 - p1*p2 =", round(p1 + p2 - p1 * p2, 4))
print("mistakes: both fail p1*p2 =", round(p1 * p2, 4), "; simple sum =", round(p1 + p2, 4))
