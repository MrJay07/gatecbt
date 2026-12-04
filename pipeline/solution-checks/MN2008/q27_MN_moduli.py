# GATE 2008 MN Q27: tangent and secant moduli from the stress-strain plot
# points read from the figure (strain in the plot's units, stress in MPa)
p1, p2, peak = (20, 30), (30, 70), (33, 73)
Et = (p2[1] - p1[1]) / (p2[0] - p1[0])
Es_peak = peak[1] / peak[0]
Es_p1 = p1[1] / p1[0]
Es_p2 = p2[1] / p2[0]
chord = (peak[1] - p1[1]) / (peak[0] - p1[0])
print(f"tangent (linear part) = (70-30)/(30-20) = {Et:.2f}")
print(f"secant to peak = 73/33 = {Es_peak:.3f}")
print(f"secant to (20,30) = {Es_p1:.2f};  secant to (30,70) = {Es_p2:.3f};  chord (20,30)-(33,73) = {chord:.3f}")
# ISRM 50 % secant: stress 36.5 MPa lies on the linear part
s50 = peak[1] / 2
e50 = p1[0] + (s50 - p1[1]) / Et
print(f"ISRM 50%: stress {s50} at strain {e50:.3f} -> secant {s50/e50:.3f}")
# unit check: 40 MPa over 10 micro-strain vs 10 milli-strain
print(f"if strain unit = 1e-6: Et = {40/10e-6/1e3:.0f} GPa;  if 1e-3: Et = {40/10e-3/1e3:.1f} GPa")
