# GATE 2022 MN Q46 - gradient of the line joining two shaft bottoms
import math
A = dict(N=670.0, E=-150.0, RL=250.0, depth=200.0)
B = dict(N=170.0, E=50.0, RL=209.0, depth=149.0)
rlA, rlB = A["RL"] - A["depth"], B["RL"] - B["depth"]
dN, dE = A["N"] - B["N"], A["E"] - B["E"]
hd = math.hypot(dN, dE)
ang = math.degrees(math.atan((rlB - rlA) / hd))
print("bottom RL: A = %.1f, B = %.1f, difference = %.1f m" % (rlA, rlB, rlB - rlA))
print("dLat = %.1f, dDep = %.1f, horizontal distance = %.4f m" % (dN, dE, hd))
print("downward gradient = %.4f deg -> %.2f (1 in %.1f)" % (ang, ang, hd / (rlB - rlA)))
print("mistakes: surface RLs -> %.2f deg; departure difference 100 -> %.2f deg"
      % (math.degrees(math.atan(41 / hd)), math.degrees(math.atan(10 / math.hypot(500, 100)))))
