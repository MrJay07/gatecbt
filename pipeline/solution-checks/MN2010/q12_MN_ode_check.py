# GATE 2010 MN Q12: theta = C ln r + D satisfies r dtheta/dr = C; test the four ODEs
import math
C, D = 3.0, 2.0
th = lambda r: C * math.log(r) + D
h = 1e-4
for r in (0.5, 1.0, 2.0, 5.0):
    d1 = (th(r + h) - th(r - h)) / (2 * h)
    d2 = (th(r + h) - 2 * th(r) + th(r - h)) / h ** 2
    print(f"r={r}: r*th'={r*d1:.5f}  A={d2 - d1/r:.5f}  B={d2 + d1:.5f}  C={r*r*d2 + d1/r:.5f}  D={d2 + d1/r:.5f}")
