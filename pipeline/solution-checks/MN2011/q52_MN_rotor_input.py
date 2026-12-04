# GATE 2011 MN Q52 - rotor input of a 3-phase induction motor
import math
P_in = math.sqrt(3) * 400 * 10 * 0.86
P_rotor = 0.95 * P_in
print("stator input =", round(P_in, 3), "W;  rotor input = 0.95 x input =", round(P_rotor, 3), "W")
print("wrong: using phase voltage 400 per phase x3:", round(3 * 400 * 10 * 0.86, 1), "; 0.95 of that:", round(0.95 * 3 * 400 * 10 * 0.86, 1))
for o in (5958, 5788, 5660, 5532):
    print(f"option {o}: implied stator loss = {100*(1 - o/P_in):.3f} %")
