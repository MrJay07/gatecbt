# GATE 2013 GA Q61: times when V = 80 - 32t lies between 32 and 64
from fractions import Fraction as F
t64 = F(80 - 64, 32); t32 = F(80 - 32, 32)
print(f"V = 64 at t = {t64}; V = 32 at t = {t32}")
for t in (F(1, 2), F(1), F(3, 2), F(3)):
    print(f"t = {t}: V = {80 - 32*t}")
