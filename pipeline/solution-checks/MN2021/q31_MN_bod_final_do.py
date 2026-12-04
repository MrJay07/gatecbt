# GATE 2021 MN Q31 - BOD5 dilution, final DO
V_sample, V_bottle = 10.0, 300.0
P = V_sample / V_bottle
DOi, BOD5 = 9.0, 60.0
DOf = DOi - BOD5 * P
print("P = %.5f" % P)
print("DO depletion = %.3f mg/l" % (BOD5 * P))
print("final DO = %.1f mg/l" % DOf)
