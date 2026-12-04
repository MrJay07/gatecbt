# GATE 2021 MN Q54 - review check: statutory quantities (CMR: 6 m3/min per person on the
# largest shift or 2.5 m3/min per tonne of daily output, whichever is larger) and regulator
RA, RB = 0.6, 0.5
for name, t in (("A", 400), ("B", 200)):
    persons = t / 1.0 / 3                       # face OMS 1.0, three equal shifts
    print("panel %s: %.1f persons/shift, per person %.0f m3/min, per tonne %.0f m3/min"
          % (name, persons, 6 * persons, 2.5 * t))
QA, QB = 2.5 * 400 / 60, 2.5 * 200 / 60
pA, pB = RA * QA**2, RB * QB**2
print("QA = %.4f, QB = %.4f m3/s; pA = %.3f Pa, pB = %.3f Pa" % (QA, QB, pA, pB))
print("regulator in B = %.4f Ns2/m8; total branch B = %.4f" % (pA / QB**2 - RB, pA / QB**2))
