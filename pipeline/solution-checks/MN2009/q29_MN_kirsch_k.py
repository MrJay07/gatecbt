# GATE 2009 MN Q29: Kirsch boundary stress, sigma_theta = P[(1+K) + 2(1-K)cos 2theta]
import math
th = math.radians(45)
c2 = math.cos(2 * th)
print(f"cos(2*45 deg) = {c2:.2e}")
# 3 = (1+K) + 2(1-K)*c2  ->  K = (3 - 1 - 2*c2)/(1 - 2*c2)
K = (3 - 1 - 2 * c2) / (1 - 2 * c2)
print(f"K = {K:.4f}")
for k in (0, 1, 2, 3):
    print(f"K={k}: sigma_theta(45 deg)/P = {(1+k) + 2*(1-k)*c2:.3f}, sidewall = {3-k}, crown = {3*k-1}")
