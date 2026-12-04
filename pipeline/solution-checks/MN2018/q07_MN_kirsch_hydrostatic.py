# GATE 2018 MN Q7: elastic stresses round a circular opening in hydrostatic stress p0 (Kirsch)
a = 1.0
print(" r/a   sigma_r/p0   sigma_theta/p0")
for r in (1.0, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0):
    sr = 1 - (a / r) ** 2
    st = 1 + (a / r) ** 2
    print(f"{r:5.2f}   {sr:9.4f}   {st:9.4f}")
