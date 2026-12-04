# GATE 2011 MN Q7: trapezoidal speed diagram, 10 s accel, 40 s full speed, 10 s retard, 450 m wind
ta, tc, tr, s = 10.0, 40.0, 10.0, 450.0
v = s/(ta/2 + tc + tr/2)
print(f"v_max = {s} / ({ta/2} + {tc} + {tr/2}) = {v:.2f} m/s")
print(f"mistake: s/total time = {s/(ta+tc+tr):.2f} m/s ; s/tc = {s/tc:.2f} m/s")
