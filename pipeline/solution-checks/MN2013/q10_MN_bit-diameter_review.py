# GATE 2013 MN Q10 (review, key marks-to-all) - bit diameter from cutting velocity
import math
v, N = 71.50, 350.0   # m/min, rev/min
D_gauge = v / (math.pi * N)            # velocity at the gauge (outer edge): v = pi D N
D_mean = 2 * v / (math.pi * N)         # mean speed of a cutting edge from centre to gauge: v = pi D N / 2
print(f"gauge reading: D = 71.50/(pi x 350) = {D_gauge:.6f} m = {D_gauge*1000:.2f} mm")
print(f"mean-edge-speed reading: D = 2 x 71.50/(pi x 350) = {D_mean*1000:.2f} mm")
for dmm in (65, 67, 68, 70):
    print(f"option {dmm} mm: gauge speed = {math.pi*dmm/1000*N:.2f} m/min; mean edge speed = {math.pi*dmm/1000*N/2:.2f} m/min")
# other slips
print(f"v/(2 pi N) = {v/(2*math.pi*N)*1000:.2f} mm; pi = 3.14: {v/(3.14*N)*1000:.2f} mm")
