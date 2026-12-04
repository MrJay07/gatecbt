# GATE 2013 MN Q37: integral of log(cos x) from 0 to pi/2 (natural log)
import math
# composite Simpson with the integrable log singularity handled by substitution:
# log cos x = log(sin(pi/2 - x)); integrate log(sin u) on (0, pi/2) as
# log(sin u) = log(sin u / u) + log u; the second part integrates exactly.
N = 200000
a, b = 0.0, math.pi / 2
h = (b - a) / N
def f(u):
    return 0.0 if u == 0 else math.log(math.sin(u) / u)
s = f(a) + f(b)
for i in range(1, N):
    s += (4 if i % 2 else 2) * f(a + i * h)
smooth = s * h / 3
exact_logu = b * math.log(b) - b      # integral of log u from 0 to b
val = smooth + exact_logu
print(f"numerical value = {val:.8f}")
print(f"-(pi/2) ln 2    = {-(math.pi/2)*math.log(2):.8f}")
print(f"-(pi/4) ln 2    = {-(math.pi/4)*math.log(2):.8f}")
