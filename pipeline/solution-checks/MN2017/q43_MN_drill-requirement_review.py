# Review of GATE 2017 MN Q43: number of blast-hole drills. Key 1 to 3; solver 2.04 / 3.
import math

V = 300000.0          # m3 of overburden per month
S, B = 6.0, 4.0       # spacing x burden, m
rate = 30.67          # m/h
hours = 5 * 2 * 5 * 4 # h/shift x shifts/day x days/week x weeks/month
need = V / (S * B)
per_drill = rate * hours
N = need / per_drill
print(f"rock per metre drilled = {S*B:.1f} m3/m; drilling needed = {need:.1f} m/month")
print(f"drill hours = {hours} h/month; one drill = {per_drill:.1f} m/month")
print(f"N = {N:.4f} -> 2.04; whole machines (round up) = {math.ceil(N)}; nearest whole = {round(N)}")
print(f"two drills give {2*per_drill:.1f} m, short by {need - 2*per_drill:.1f} m ({(need - 2*per_drill)/need*100:.2f} %)")
print(f"mistake: one shift only ({hours//2} h) -> {need/(rate*hours/2):.4f}")
print(f"mistake: 7 days/week ({5*2*7*4} h) -> {need/(rate*5*2*7*4):.4f}")
