# Q29 (MN2017): reciprocal levelling
# Instrument at P (near A): A = 1.725, B = 2.835 ; at Q (near B): A = 0.835, B = 1.545
a1, b1 = 1.725, 2.835
a2, b2 = 0.835, 1.545
d1 = b1 - a1
d2 = b2 - a2
fall = (d1 + d2) / 2
err = (d1 - d2) / 2
RL_A = 125.0
RL_B = RL_A - fall
print(f"apparent fall (P) = {d1:.3f} m, apparent fall (Q) = {d2:.3f} m")
print(f"true fall A->B = ({d1:.3f}+{d2:.3f})/2 = {fall:.3f} m")
print(f"combined collimation/curvature/refraction error = {err:.3f} m")
print(f"RL of B = 125.000 - {fall:.3f} = {RL_B:.3f} m")
print(f"mistakes: P only -> {RL_A - d1:.3f}, Q only -> {RL_A - d2:.3f}, rise instead of fall -> {RL_A + fall:.3f}")
