# GATE 2019 MN Q42 (review): independent network check of the booster that stops flow in B.
# Original state fixes the resistances; then the whole network is solved for a given booster
# pressure, and the booster pressure is found that makes Q_B = 0.
import math

fan = lambda q: 1700 - 10 * q
QA0, QB0, dp_split = 30.0, 40.0, 400.0
Q0 = QA0 + QB0
P0 = fan(Q0)
RA, RB = dp_split / QA0**2, dp_split / QB0**2
RS = (P0 - dp_split) / Q0**2          # shafts and common airways, fixed square-law resistance
print(f"original: Q = {Q0} m3/s, P = {P0} Pa, RA = {RA:.5f}, RB = {RB:.5f}, Rs = {RS:.6f}")


def sq(x, r):  # signed flow through resistance r for pressure drop x
    return math.copysign(math.sqrt(abs(x) / r), x)


def solve(pb):
    """Return (Q_A, Q_B, fan P) for booster pressure pb in A; d = pressure drop across the split."""
    def resid(d):
        qa, qb = sq(d + pb, RA), sq(d, RB)
        q = qa + qb
        return fan(q) - RS * q * abs(q) - d
    lo, hi = -5000.0, 5000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if resid(lo) * resid(mid) <= 0:
            hi = mid
        else:
            lo = mid
    d = (lo + hi) / 2
    qa, qb = sq(d + pb, RA), sq(d, RB)
    return qa, qb, fan(qa + qb)


print("no booster:", tuple(round(v, 3) for v in solve(0.0)))
# find booster pressure giving Q_B = 0
lo, hi = 0.0, 6000.0
for _ in range(200):
    mid = (lo + hi) / 2
    if solve(mid)[1] > 0:
        lo = mid
    else:
        hi = mid
pb = (lo + hi) / 2
qa, qb, p = solve(pb)
print(f"booster pressure for Q_B = 0: {pb:.1f} Pa; Q_A = {qa:.4f} m3/s, Q_B = {qb:.2e}")
print(f"main fan operating pressure = {p:.4f} Pa -> {p:.2f}")
