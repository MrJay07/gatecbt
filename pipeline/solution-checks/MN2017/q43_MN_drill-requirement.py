# GATE 2017 MN Q43: number of blast hole drills for 300000 m3/month
import math
V = 300000.0           # m3 per month
S, B = 6.0, 4.0        # m
hrs = 5 * 2 * 5 * 4    # h/shift * shifts/day * days/week * weeks/month
rate = 30.67           # m/h
metres = V / (S * B)
per_drill = rate * hrs
n = metres / per_drill
print(f"rock broken per metre drilled = {S*B} m3/m")
print(f"drilling needed = {metres:.1f} m/month; drill hours = {hrs} h/month")
print(f"one drill drills {per_drill:.1f} m/month")
print(f"drills required = {n:.4f} -> {math.ceil(n)} whole drills")
print(f"rate that would give exactly 2 drills = {metres/(2*hrs):.2f} m/h")
print(f"mistake: hours = 5 x 2 x 7 x 4 = {5*2*7*4} h -> {metres/(rate*5*2*7*4):.2f}")
