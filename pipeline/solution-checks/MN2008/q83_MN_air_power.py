# GATE 2008 MN Q83: total air power, using Q = 30 m^3/s from Q82
RA, RB, Rs, QA = 0.5, 2.0, 0.7, 20.0
QB = (RA * QA**2 / RB) ** 0.5
Q = QA + QB
Rp = 1 / (1 / RA**0.5 + 1 / RB**0.5) ** 2
R = Rs + Rp
p = R * Q**2
print(f"Q = {Q:.1f} m^3/s; R_parallel = {Rp:.4f}; R_total = {R:.4f} Ns^2/m^8")
print(f"p = {p:.1f} Pa (= {Rs*Q**2:.0f} + {RA*QA**2:.0f}); air power = {p*Q/1000:.2f} kW")
print(f"(shafts only: {Rs*Q**3/1000:.2f} kW; adding RA+RB in series: {(Rs+RA+RB)*Q**3/1000:.1f} kW)")
for opt, kw in (("A", 82.9), ("B", 48.9), ("D", 27.9)):
    print(f"option {opt} {kw} kW implies p = {kw*1000/Q:.0f} Pa at {Q:.0f} m^3/s")
