# GATE 2009 MN Q54: RL of A from tacheometer at B (angle of elevation)
import math
k, C = 100.0, 1.9
s = 5.36 - 0.80
th = math.radians(26 + 36 / 60)
V = k * s * math.sin(2 * th) / 2 + C * math.sin(th)
RLB, HI, h = 150.0, 1.2, 3.08
RLA = RLB + HI + V - h
print("V = %.3f + %.3f = %.3f m" % (k * s * math.sin(2 * th) / 2, C * math.sin(th), V))
print("RL A = %.1f + %.1f + %.3f - %.2f = %.3f m" % (RLB, HI, V, h, RLA))
print("mistake: omit HI -> %.2f ; add middle reading -> %.2f ; omit middle reading -> %.2f"
      % (RLB + V - h, RLB + HI + V + h, RLB + HI + V))
