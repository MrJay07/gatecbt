# GATE 2008 MN Q82: parallel splits A and B, Q_A = 20 m^3/s
RA, RB, QA = 0.5, 2.0, 20.0
p = RA * QA**2
QB = (p / RB) ** 0.5
print(f"p(split) = {p:.1f} Pa; Q_B = sqrt({p:.0f}/{RB}) = {QB:.2f} m^3/s; total = {QA+QB:.2f} m^3/s")
print(f"(splitting in inverse ratio of R: Q_B = 20*0.5/2 = {QA*RA/RB:.1f} -> total {QA + QA*RA/RB:.1f})")
print(f"option B 27 -> Q_B = 7: p_B = {RB*7**2:.0f} Pa vs p_A = {p:.0f} Pa")
