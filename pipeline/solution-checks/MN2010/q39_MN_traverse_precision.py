# GATE 2010 MN Q39: closing error of closed traverse, perimeter 425 m
import math
dL, dD, P = 0.25, -0.44, 425.0
e = math.hypot(dL, dD)
print("closing error =", round(e, 4), "m")
print("precision = 1 in", round(P / e, 1))
print("with e rounded to 0.51 m: 1 in", round(P / 0.51, 1))
print("wrong: sum of errors 0.69 -> 1 in", round(P / 0.69, 1), "; departure only -> 1 in", round(P / 0.44, 1))
