# GATE 2012 MN Q54-55: series-parallel mine resistance and split quantity
import math
R1, R2, Ru, Rd, Rf = 100.0, 120.0, 10.0, 20.0, 5.0
Rp = (1 / math.sqrt(R1) + 1 / math.sqrt(R2)) ** -2
R = Rp + Ru + Rd + Rf
print("Rp =", round(Rp, 4), "; R_total =", round(R, 4), "N s2 m-8")
for p in (15e6, 15e3):
    Q = math.sqrt(p / R)
    Q1 = Q * math.sqrt(Rp / R1)
    print("p = %g Pa: Q = %.3f m3/s; Q(100 branch) = %.3f; Q(120 branch) = %.3f" % (p, Q, Q1, Q * math.sqrt(Rp / R2)))
print("split ratio Q100/Q = sqrt(Rp/R1) =", round(math.sqrt(Rp / R1), 5))
print("option C of Q54 = p/R with p = 15000:", round(15000 / R, 2), "(rounded R = 62.41 gives", round(15000 / 62.41, 2), ")")
print("option D of Q54 = 15000/45 =", round(15000 / 45, 2), "; option B = sqrt of that =", round(math.sqrt(15000 / 45), 2))
print("Q55 options: sqrt(62.41) =", round(math.sqrt(62.41), 2), "; sqrt(62.41/100) =", round(math.sqrt(0.6241), 2))
Qa = 4.16
print("using Q54 option A = 4.16: Q100 =", round(Qa * math.sqrt(Rp / R1), 3), "; Q/sqrt(R1)-style slip =", round(Qa / 10, 3))
print("pressure implied by Q = 4.16:", round(R * Qa ** 2, 1), "Pa")
