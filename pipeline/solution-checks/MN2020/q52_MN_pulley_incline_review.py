# GATE 2020 MN Q52 (review): block on a 45 deg plane, rope over a fixed pulley to a train of three movable pulleys
import math
W, mu, th = 10.0, 0.2, math.radians(45)
T = W*(math.sin(th) + mu*math.cos(th))   # tension to start the block up the plane
t = T
for i in range(3):                       # each movable pulley: two strands of t up, its axle rope carries 2t
    t = 2*t
P = t
print(f"T = {T:.5f} N ; P = 8T = {P:.5f} -> {P:.2f}")
# virtual work: P lowered by x -> each stage doubles the rope pay-out, block moves 8x
x = 1e-3
print(f"virtual work: P*x = {P*x:.6f}, T*(8x) = {T*8*x:.6f}")
print("key 67.00-69.00:", 67.0 <= round(P, 2) <= 69.0)
