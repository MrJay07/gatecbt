# GATE 2009 MN Q57: fan pressure from motor input and combined efficiency
Pin, eta, Q = 75e3, 0.70, 105.0
p = Pin * eta / Q
print("air power = %.0f W, fan pressure = %.2f Pa" % (Pin * eta, p))
print("mistake: Pin/(eta Q) = %.1f Pa ; Pin/Q = %.1f Pa" % (Pin / (eta * Q), Pin / Q))
print("efficiency applied twice: %.1f Pa" % (Pin * eta * eta / Q))
for popt in (50, 350, 500, 650):
    print("option %d Pa implies combined efficiency %.3f" % (popt, popt * Q / Pin))
