# GATE 2008 MN Q48: current in a parallel-series blasting circuit (4 rows x 10 dets)
V = 440.0
Rd, n_det, rows = 2.0, 40, 4
per_row = n_det // rows
R_conn = 0.5 * 100      # connecting wire
R_bus = 0.5 * 100       # bus wire
R_fire = 0.01 * 200     # firing line
R_row = per_row * Rd
R_bank = R_row / rows
print("row = %.1f ohm, bank of 4 rows = %.3f ohm" % (R_row, R_bank))
print("R_conn = %.1f, R_bus = %.1f, R_fire = %.1f" % (R_conn, R_bus, R_fire))
cases = {
    "bank + conn + bus + fire (lumped)": R_bank + R_conn + R_bus + R_fire,
    "conn shared 25 m/row inside rows": (R_row + R_conn / rows) / rows + R_bus + R_fire,
    "bank + conn + bus/2 + fire": R_bank + R_conn + R_bus / 2 + R_fire,
    "all 40 in series + conn + bus + fire": n_det * Rd + R_conn + R_bus + R_fire,
    "all 40 in series + fire only": n_det * Rd + R_fire,
}
for k, R in cases.items():
    print("%-40s R = %8.3f ohm  I = %.4f A" % (k, R, V / R))
for opt, I in (("A", 5.36), ("B", 3.51), ("C", 4.83), ("D", 2.57)):
    print("option %s %.2f A needs R = %.2f ohm" % (opt, I, V / I))
