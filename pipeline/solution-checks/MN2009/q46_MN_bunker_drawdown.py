# GATE 2009 MN Q46: bunker with 2 x 400 tph in, 1200 tph out, 10000 t initial
B0, qin, qout = 10000.0, 2 * 400.0, 1200.0
t = B0 / (qout - qin)
print("net drawdown = %.0f tph, time to empty = %.2f h" % (qout - qin, t))
print("mistake: ignoring inflow -> %.2f h" % (B0 / qout))
print("mistake: one feeder only -> %.2f h" % (B0 / (qout - 400)))
