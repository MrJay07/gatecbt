# GATE 2011 MN Q53 - shaft output (uses rotor input from Q52)
import math
P_rotor = 0.95 * math.sqrt(3) * 400 * 10 * 0.86
cu, mech = 0.04 * P_rotor, 0.03 * P_rotor
out = P_rotor - cu - mech
print("rotor input =", round(P_rotor, 3), " rotor Cu loss =", round(cu, 3), " mech loss =", round(mech, 3))
print("shaft output =", round(out, 3), "W")
print("wrong: only Cu loss ->", round(0.96 * P_rotor, 2), "; only mech ->", round(0.97 * P_rotor, 2))
for o in (5562, 5490, 5434, 5264):
    print(f"option {o}: implied rotor-side loss = {100*(1 - o/P_rotor):.3f} %")
