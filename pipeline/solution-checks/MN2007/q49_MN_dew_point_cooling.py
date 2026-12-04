# Q49: sensible cooling of 10 kg air until saturation; c = 1.020 kJ/kg C (printed 1020, read as J/kg C)
m, c, Q, T1 = 10.0, 1.020, 200.0, 35.0
dT = Q/(m*c)
print(f"dT = {Q}/({m}*{c}) = {dT:.3f} C, dew point = {T1-dT:.2f} C")
print(f"literal 1020 kJ/kg C: dT = {Q/(m*1020):.5f} C")
print(f"c = 1.005: dew point = {T1-Q/(m*1.005):.2f} C")
for opt in (33.0, 27.3, 12.9):
    print(f"option {opt}: dT = {T1-opt:.1f} C, heat = {m*c*(T1-opt):.1f} kJ")
