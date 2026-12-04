# GATE 2017 MN Q48: CMR 1957 minimum air, parallel panels, regulator, fan static pressure
import math
persons = {'A': 200, 'B': 250}; output = {'A': 400, 'B': 500}
R = {'A': 0.3, 'B': 0.4}; Rs = 0.5
Q = {}
for k in 'AB':
    q1 = 6.0 * persons[k]; q2 = 2.5 * output[k]
    Q[k] = max(q1, q2) / 60.0
    print(f"panel {k}: 6 x {persons[k]} = {q1:.0f} m3/min, 2.5 x {output[k]} = {q2:.0f} m3/min -> {Q[k]:.4f} m3/s")
p = {k: R[k]*Q[k]**2 for k in 'AB'}
print(f"panel pressure drops: A = {p['A']:.2f} Pa, B = {p['B']:.2f} Pa")
reg = max(p.values()) - p['A']
Qt = Q['A'] + Q['B']
ps_shaft = Rs*Qt**2
pf = ps_shaft + max(p.values())
print(f"regulator in A = {reg:.2f} Pa; total Q = {Qt:.2f} m3/s; shaft+trunk loss = {ps_shaft:.2f} Pa")
print(f"fan static pressure = {pf:.2f} Pa")
# alternatives / mistakes
QA_nat = math.sqrt(p['B']/R['A']); Qt2 = QA_nat + Q['B']
print(f"no regulator: Q_A = {QA_nat:.4f}, total = {Qt2:.4f}, fan = {Rs*Qt2**2 + p['B']:.2f} Pa")
print(f"mistake: sum of all losses in series = {ps_shaft + p['A'] + p['B']:.2f} Pa")
Re = (1/(1/math.sqrt(R['A']) + 1/math.sqrt(R['B'])))**2
print(f"mistake: equivalent parallel resistance with Q = 45 -> {(Rs + Re)*Qt**2:.2f} Pa (Re = {Re:.5f})")
print(f"mistake: tonnage rule only (1000, 1250 m3/min) -> {Rs*(1000/60+1250/60)**2 + 0.4*(1250/60)**2:.2f} Pa")
