# GATE 2008 MN Q41: net cash flow of mining the blocks
waste = 10 * 600 * 100        # blocks x m3 x Rs/m3
ore_t = 5 * 400
ore_cost = ore_t * 150
revenue = ore_t * 500
net = revenue - ore_cost - waste
print("waste cost =", waste, " ore t =", ore_t, " ore cost =", ore_cost, " revenue =", revenue)
print("net = Rs %d = %.2f lakh" % (net, net / 1e5))
print("mistake (ignore waste) = %.2f lakh" % ((revenue - ore_cost) / 1e5))
