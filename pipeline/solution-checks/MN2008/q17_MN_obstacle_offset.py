# GATE 2008 MN Q17: prolonging a line past an obstacle.
# RPQ is a straight line, PS is perpendicular to it at P, and angle RSQ = 90 deg.
# In right triangle RSQ, SP is the altitude to the hypotenuse, so PS^2 = RP * PQ.
import math
RP, PS = 80.0, 72.0
PQ = PS**2 / RP
print(f"PQ = PS^2/RP = {PS**2:.0f}/{RP:.0f} = {PQ:.2f} m")
# check with coordinates: P=(0,0), R=(0,-80), S=(72,0), Q=(0,PQ)
SR = (0 - PS, -RP - 0); SQ = (0 - PS, PQ - 0)
dot = SR[0]*SQ[0] + SR[1]*SQ[1]
print("check SR.SQ =", round(dot, 9), "(zero means angle RSQ = 90 deg)")
print("RQ =", RP + PQ, " RS =", round(math.hypot(PS, RP), 3), " SQ =", round(math.hypot(PS, PQ), 3))
