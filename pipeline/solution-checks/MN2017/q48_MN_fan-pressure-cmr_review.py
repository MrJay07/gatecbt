# Review of GATE 2017 MN Q48: fan static pressure for the CMR 1957 minimum air quantities.
# Key 1185 to 1189; solver 1262.5 (regulator in panel A). Find the reading that gives about 1187.
import math

persons = {"A": 200, "B": 250}
output = {"A": 400, "B": 500}     # t/day
R = {"A": 0.3, "B": 0.4}          # N s^2 m^-8
Rs = 0.5                          # shafts and trunk airways, in series with the whole mine

Q = {}
for k in "AB":
    q_men, q_ton = 6.0 * persons[k], 2.5 * output[k]
    Q[k] = max(q_men, q_ton) / 60.0
    print(f"panel {k}: 6 x {persons[k]} = {q_men:.0f}, 2.5 x {output[k]} = {q_ton:.0f} m3/min -> {Q[k]:.2f} m3/s")
Qt = Q["A"] + Q["B"]
print(f"total statutory quantity = {Qt:.2f} m3/s (mine as a whole: 6 x 450 = {6*450} m3/min = {6*450/60:.0f} m3/s)")

# Equivalent resistance of the two parallel panels (square law): 1/sqrt(Re) = 1/sqrt(RA) + 1/sqrt(RB)
inv = 1 / math.sqrt(R["A"]) + 1 / math.sqrt(R["B"])
Re = 1 / inv ** 2
Rm = Rs + Re
print(f"1/sqrt(RA) = {1/math.sqrt(R['A']):.5f}, 1/sqrt(RB) = {1/math.sqrt(R['B']):.5f}, sum = {inv:.5f}")
print(f"Re (panels in parallel) = {Re:.5f}; mine resistance = {Rs} + {Re:.5f} = {Rm:.5f} N s2 m-8")
p_shaft = Rs * Qt ** 2
p_panels = Re * Qt ** 2
p_fan = Rm * Qt ** 2
print(f"shaft+trunk loss = {p_shaft:.2f} Pa; panel loss = {p_panels:.2f} Pa; fan = {p_fan:.2f} Pa  <-- key reading")

# natural split of the 45 m3/s
QA = Qt * (1 / math.sqrt(R["A"])) / inv
QB = Qt - QA
print(f"natural split: QA = {QA:.2f} m3/s (needs {Q['A']:.0f}), QB = {QB:.2f} m3/s (needs {Q['B']:.0f})")
print(f"check: RA*QA^2 = {R['A']*QA**2:.2f} Pa, RB*QB^2 = {R['B']*QB**2:.2f} Pa")

# stricter readings that guarantee each panel its own minimum
pA, pB = R["A"] * Q["A"] ** 2, R["B"] * Q["B"] ** 2
print(f"regulator in A: pA = {pA:.1f}, pB = {pB:.1f}, regulator = {pB - pA:.1f} Pa, fan = {p_shaft + pB:.2f} Pa")
QA_free = math.sqrt(pB / R["A"])
print(f"no regulator, B at 25 m3/s: QA = {QA_free:.2f}, total = {QA_free + Q['B']:.2f}, fan = {Rs*(QA_free + Q['B'])**2 + pB:.2f} Pa")

# common mistakes
Re_elec = 1 / (1 / R["A"] + 1 / R["B"])
print(f"mistake: electrical parallel rule Re = {Re_elec:.5f} -> fan = {(Rs + Re_elec) * Qt**2:.2f} Pa")
print(f"mistake: panels in series with the shafts -> {p_shaft + pA + pB:.2f} Pa")
Qt_ton = (2.5 * output["A"] + 2.5 * output["B"]) / 60
print(f"mistake: tonnage rule only, Q = {Qt_ton:.2f} m3/s -> fan = {Rm * Qt_ton**2:.2f} Pa")
print(f"mistake: shaft and trunk resistance left out -> {p_panels:.2f} Pa")
