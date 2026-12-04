# GATE 2016 MN Q47 - U-tube with kerosene over water in the P1 limb
g, rw, sg = 9.81, 1000.0, 0.8
hk = (14.0 - 7.0) / 100   # kerosene column, m
hw = (7.0 - 3.0) / 100    # water level difference (P1 limb higher), m
pk = sg * rw * g * hk; pw = rw * g * hw
d = -(pk + pw)
print("kerosene head = %.3f Pa, water head = %.3f Pa" % (pk, pw))
print("P1 - P2 = %.3f Pa" % d)
print("with g = 9.8: %.3f Pa" % (-(sg * rw * 9.8 * hk + rw * 9.8 * hw)))
print("mistake - kerosene ignored: %.2f; kerosene sign wrong: %.2f" % (-pw, pk - pw))
