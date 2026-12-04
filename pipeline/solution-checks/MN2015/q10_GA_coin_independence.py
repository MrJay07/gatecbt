# GATE 2015 MN GA Q10: three tosses; X = HH in first two, Y = T on third, Z = two tails
from itertools import product
from fractions import Fraction as F
S = list(product("HT", repeat=3))
P = lambda ev: F(sum(1 for s in S if ev(s)), len(S))
X = lambda s: s[0] == "H" and s[1] == "H"
Y = lambda s: s[2] == "T"
for label, Z in (("exactly two tails", lambda s: s.count("T") == 2),
                 ("at least two tails", lambda s: s.count("T") >= 2)):
    print("Z =", label)
    print("  P(X)=%s P(Y)=%s P(Z)=%s" % (P(X), P(Y), P(Z)))
    print("  X,Y: P(XY)=%s  P(X)P(Y)=%s" % (P(lambda s: X(s) and Y(s)), P(X) * P(Y)))
    print("  Y,Z: P(YZ)=%s  P(Y)P(Z)=%s" % (P(lambda s: Y(s) and Z(s)), P(Y) * P(Z)))
    print("  X,Z: P(XZ)=%s  P(X)P(Z)=%s" % (P(lambda s: X(s) and Z(s)), P(X) * P(Z)))
