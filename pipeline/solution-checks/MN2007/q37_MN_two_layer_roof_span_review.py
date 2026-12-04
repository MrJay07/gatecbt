# GATE 2007 MN Q37 (review): two-layer immediate roof, fixed-end beams (Obert & Duvall), FS = 4
import math
E1, E2 = 60.0, 40.0      # GPa
R1, R2 = 20.0, 10.0      # MPa, modulus of rupture
g1, g2 = 25.0, 20.0      # kN/m3
t1, t2 = 5.0, 2.5        # m
FS = 4.0
S = E1 * t1**3 + E2 * t2**3
q1 = E1 * t1**3 * (g1 * t1 + g2 * t2) / S          # kPa on layer 1
print(f"q1 = {q1:.3f} kPa (own weight {g1*t1:.0f} kPa) -> layer 2 rests on layer 1")
span = lambda q, t, sig: math.sqrt(2 * t * t * sig / q)  # fixed-end: sigma = q L^2 / (2 t^2)
L1 = span(q1, t1, R1 / FS * 1000)
print(f"layer 1, own MOR 20 MPa -> 5000 kPa allowable: L = {L1:.3f} m  (option D 39.34)")
# stress in layer 2 when the two layers bend together (same curvature): sigma2 = 6 M Ei ti / sum(E t^3), M = q_tot L^2/12
qt = g1 * t1 + g2 * t2
c2 = 6 * (qt / 12) * E2 * t2 / S
print(f"layer 2 check: sigma2 = {c2:.4f} L^2 kPa -> L = {math.sqrt(R2/FS*1000/c2):.2f} m (does not govern)")
for name, sig in (("mean MOR 15 MPa", 15 / FS * 1000), ("layer-2 MOR 10 MPa", 10 / FS * 1000)):
    print(f"{name}: L = {span(q1, t1, sig):.3f} m")
print(f"mean MOR with q1 rounded to 161.6 kPa: L = {span(161.6, t1, 3750):.3f} m (option B 34.06)")
print(f"simply supported, own weight only: L = {math.sqrt(4*t1**2*5000/(3*g1*t1)):.3f} m (option C 36.54)")
# other readings checked (none gives 34.06)
# (i) layer order reversed: weaker layer 2 as the immediate roof
q2 = E2 * t2**3 * (g2 * t2 + g1 * t1) / S
print(f"reversed: load on layer 2 = {q2:.2f} kPa < own weight {g2*t2:.0f} -> layers separate; "
      f"layer 2 span {span(g2*t2, t2, R2/FS*1000):.2f} m, layer 1 span {span(g1*t1, t1, R1/FS*1000):.2f} m")
# (ii) fully bonded composite (transformed section, layer 2 on top), fixed ends, M = q_tot L^2 / 12
n = E2 / E1
A1, A2 = t1, n * t2
ybar = (A1 * t1 / 2 + A2 * (t1 + t2 / 2)) / (A1 + A2)
I = t1**3 / 12 + A1 * (ybar - t1 / 2)**2 + n * t2**3 / 12 + A2 * (t1 + t2 / 2 - ybar)**2
k_top2 = n * (qt / 12) * (t1 + t2 - ybar) / I          # layer-2 top fibre at abutment, per L^2
k_bot1 = (qt / 24) * ybar / I                           # layer-1 bottom fibre at midspan, per L^2
L_comp = min(math.sqrt(R2 / FS * 1000 / k_top2), math.sqrt(R1 / FS * 1000 / k_bot1))
print(f"bonded composite: ybar = {ybar:.4f} m, I = {I:.3f} m4, governing span = {L_comp:.2f} m")
