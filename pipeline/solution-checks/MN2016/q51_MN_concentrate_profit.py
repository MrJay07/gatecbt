# GATE 2016 MN Q51 - profit per tonne of concentrate
price, gc, go, rec, cost = 125000.0, 0.25, 0.008, 0.75, 2520.0
ore = gc / (go * rec)
print("ore per t concentrate = %.4f t; cost = Rs %.2f; profit = Rs %.2f" % (ore, ore * cost, price - ore * cost))
o2 = gc / go
print("mistake - recovery ignored: ore %.2f t, profit Rs %.2f" % (o2, price - o2 * cost))
print("mistake - recovery multiplied: ore %.4f t, profit Rs %.2f" % (gc * rec / go, price - gc * rec / go * cost))
