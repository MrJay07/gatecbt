# GATE 2024 MN Q61: site constants from two PPV readings
import math
Q = 1200.0
sq = math.sqrt(Q)
DA, VA, DB, VB = 100.0, 112.5, 300.0, 20.3
SA, SB = DA / sq, DB / sq
beta = math.log(VA / VB) / math.log(SB / SA)
K = VA * SA**beta
D = 200.0
S = D / sq
ppv = K * S**(-beta)
print(f"sqrt(Q) = {sq:.4f}, SD_A = {SA:.5f}, SD_B = {SB:.5f}")
print(f"beta = {beta:.5f}, K = {K:.4f}")
print(f"SD(200) = {S:.5f}, PPV = {ppv:.4f} mm/s -> {ppv:.2f}")
print(f"check B: {K*SB**(-beta):.3f}")
print(f"mistake (linear interpolation) = {(VA+VB)/2:.2f}")
print(f"ln(VA/VB) = {math.log(VA/VB):.5f}, ln 3 = {math.log(3):.5f}, 2^beta = {2**beta:.5f}, direct = {VA/2**beta:.4f}")
