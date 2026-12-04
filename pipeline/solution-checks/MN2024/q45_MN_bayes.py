# GATE 2024 MN Q45: Bayes theorem
pr = [0.60, 0.25, 0.15]
pb = [0.02, 0.03, 0.04]
joint = [p*q for p, q in zip(pr, pb)]
tot = sum(joint)
print("joint =", joint, "total =", round(tot, 6))
print(f"P(M1 | below grade) = {joint[0]/tot:.6f} -> {joint[0]/tot:.2f}")
print(f"mistake P(M1 and below) = {joint[0]:.3f}")
