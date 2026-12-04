# GATE 2007 MN Q81: standard time = basic time x (1 + allowances) (linked to Q80)
bt = 18.0 * 0.90
allow = 0.05 + 0.04 + 0.01
st = bt * (1 + allow)
print("basic time = %.2f min, allowances = %.0f%%" % (bt, allow * 100))
print("standard time = %.3f min" % st)
print("allowances on observed time: %.3f min" % (18.0 * (1 + allow)))
print("allowances deducted: %.3f min" % (bt * (1 - allow)))
