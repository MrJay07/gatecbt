# GATE 2022 MN Q50 - tributary area pillar stress change, e = 0.15 -> 0.25
e1, e2 = 0.15, 0.25
ratio = (1 - e1) / (1 - e2)
print("sigma_p2/sigma_p1 = %.6f, change = %.4f %% -> %.2f" % (ratio, 100 * (ratio - 1), 100 * (ratio - 1)))
print("mistakes: (e2-e1)/e1 = %.2f %%; based on new stress = %.2f %%"
      % (100 * (e2 - e1) / e1, 100 * (1 - (1 - e2) / (1 - e1))))
