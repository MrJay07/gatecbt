# GATE 2021 MN Q54 - regulator resistance, parallel panels (CMR air quantities)
RA, RB = 0.6, 0.5
outA, outB, oms, shifts = 400.0, 200.0, 1.0, 3
for crit in ("per tonne", "per person"):
    if crit == "per tonne":
        QA, QB = 2.5 * outA / 60, 2.5 * outB / 60          # m3/s
    else:
        QA, QB = 6 * outA / oms / shifts / 60, 6 * outB / oms / shifts / 60
    pA, pB = RA * QA**2, RB * QB**2
    Rreg = pA / QB**2 - RB
    print("%s: QA = %.4f, QB = %.4f m3/s, pA = %.3f Pa, pB = %.3f Pa, Rreg = %.4f" % (crit, QA, QB, pA, pB, Rreg))
QA, QB = 2.5 * outA / 60, 2.5 * outB / 60
print("governing (larger) quantities: QA = %.4f m3/s, QB = %.4f m3/s" % (QA, QB))
print("Regulator in panel B = %.2f Ns2/m8" % (RA * QA**2 / QB**2 - RB))
print("mistake (difference of resistances) = %.2f" % (RA - RB))
