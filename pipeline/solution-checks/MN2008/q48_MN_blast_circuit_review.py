# GATE 2008 MN Q48 (review): parallel-series blasting circuit, 40 detonators in 4 rows of 10, 440 V exploder.
# The connecting wire joins the detonators within the rows, so each row carries a quarter of it in series.
import math

V = 440.0
r_det, n_det, rows = 2.0, 40, 4
per_row = n_det // rows
R_conn = 0.5 * 100   # connecting wire, 100 m at 0.5 ohm/m
R_bus = 0.5 * 100    # bus wire, 100 m at 0.5 ohm/m
R_fire = 0.01 * 200  # firing line, 200 m at 0.01 ohm/m

R_row = per_row * r_det + R_conn / rows
R_bank = R_row / rows
R_total = R_bank + R_bus + R_fire
I = V / R_total
print("row: %d x %.0f + %.1f (25 m of connecting wire) = %.2f ohm" % (per_row, r_det, R_conn / rows, R_row))
print("4 rows in parallel: %.3f ohm" % R_bank)
print("total = %.3f + %.1f (bus) + %.1f (firing line) = %.3f ohm" % (R_bank, R_bus, R_fire, R_total))
print("I = 440 / %.3f = %.4f A  (rounded 7.32, truncated %.2f)" % (R_total, I, math.floor(I * 100) / 100))
print("current per row = %.4f A" % (I / rows))

# other readings
R_lumped = per_row * r_det / rows + R_conn + R_bus + R_fire
print("connecting wire lumped in series with the bank: R = %.1f ohm, I = %.4f A" % (R_lumped, V / R_lumped))
for opt, Iopt in (("A", 5.36), ("B", 3.51), ("C", 4.83), ("D", 2.57)):
    print("option %s %.2f A needs R = %.2f ohm" % (opt, Iopt, V / Iopt))
print("key 7.31 A needs R = %.2f ohm" % (V / 7.31))
