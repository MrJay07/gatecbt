# Q47: Kirsch boundary stress, vertical s0, horizontal k s0
import math
def st(k, th_deg):  # theta from horizontal axis (springline)
    th = math.radians(th_deg)
    return (1 + k) + 2 * (1 - k) * math.cos(2 * th)
# (3-k)/(1+k) = 2  ->  k = 1/3
k = 1 / 3
print("k =", round(k, 4), "->", f"{k:.2f}")
print("sigma_A/s0 =", round(st(k, 0), 4), " sigma_B/s0 =", round(st(k, 45), 4), " ratio =", round(st(k, 0) / st(k, 45), 4))
# wrong: treating A as roof point: (3k-1)/(1+k) = 2 -> k = 3
print("A taken as crown: k =", 3.0, " ratio check", round(st(3.0, 90) / st(3.0, 45), 4))
