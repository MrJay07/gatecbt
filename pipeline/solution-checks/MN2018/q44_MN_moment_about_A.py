# GATE 2018 MN Q44: moments about A, clockwise positive, all forces downward
forces = [(3, -120), (7, -70), (9, +50)]   # (N, x relative to A, + to the right)
M = sum(F * x for F, x in forces)          # downward force at +x gives clockwise
for F, x in forces:
    print(F, "N at", x, "m ->", F*x, "N m")
print("resultant moment =", M, "N m")
print("mistake 3 N at 50 m (120-70):", 9*50 - 3*50 - 7*70)
