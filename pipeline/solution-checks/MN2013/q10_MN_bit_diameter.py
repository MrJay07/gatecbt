# GATE 2013 MN Q10: bit diameter from cutting (peripheral) velocity v = pi D N
import math
v = 71.50   # m/min
N = 350.0   # rev/min
D = v / (math.pi * N)
print(f"pi*N = {math.pi*N:.4f} m/min per m of diameter")
print(f"D = {D:.6f} m = {D*1000:.3f} mm")
# mistake: using radius formula v = 2 pi r N with r read as D
print(f"v/(2 pi N) = {v/(2*math.pi*N)*1000:.3f} mm")
for dmm in (65, 67, 68, 70):
    print(f"D = {dmm} mm -> v = {math.pi*dmm/1000*N:.2f} m/min")
