# GATE 2010 MN Q44: 6x7 rope, wire d = 2.5 mm, UTS 1800 MPa, rope 37 N/m, cage 60 kN, depth 200 m
import math
n = 6 * 7
a_wire = math.pi / 4 * 2.5 ** 2          # mm2
A = n * a_wire
BS = A * 1800 / 1000                     # kN
W = 60 + 37 * 200 / 1000                 # kN
print("wire area =", round(a_wire, 4), "mm2; steel area =", round(A, 2), "mm2")
print("breaking strength =", round(BS, 2), "kN; static load =", W, "kN")
print("FOS =", round(BS / W, 3))
print("ignoring rope weight: FOS =", round(BS / 60, 3))
