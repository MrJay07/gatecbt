# GATE 2016 GA Q6: P ~ N(105, 25), Q ~ N(85, 5)
import math
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
mP, sP, mQ, sQ = 105, 25, 85, 5
# central 68 % and 95 % ranges
for k in (1, 2):
    print(f"+/-{k} sd: P {mP-k*sP}..{mP+k*sP} (width {2*k*sP}), Q {mQ-k*sQ}..{mQ+k*sQ} (width {2*k*sQ})")
# chance a single P student scores below the Q mean / below Q's +2 sd mark
print(f"Pr(P < 85) = {Phi((85-mP)/sP):.4f}")
print(f"Pr(P < 95) = {Phi((95-mP)/sP):.4f}")
# chance a single Q student beats the P mean
print(f"Pr(Q > 105) = {1-Phi((105-mQ)/sQ):.6f}")
# chance a random P student scores below a random Q student: D = P - Q ~ N(20, sqrt(25^2+5^2))
sD = math.sqrt(sP**2 + sQ**2)
print(f"Pr(P_i < Q_j) = {Phi((0-20)/sD):.4f}")
# median of a normal distribution = mean
print(f"median of P = mean = {mP}")
