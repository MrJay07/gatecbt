# GATE 2022 MN Q63 (review pass) - ultimate pit width L for a dipping coal seam
# Seam: true thickness 12 m, dip 30 deg, roof outcrop O at the surface; pit wall 45 deg from crest C.
# Limit: instantaneous stripping ratio 10 m3/t, coal density 1.41 t/m3. L = horizontal C to O.
import math

t, dip, slope, SR, rho = 12.0, 30.0, 45.0, 10.0, 1.41
a, b = math.radians(dip), math.radians(slope)
SRv = SR * rho                      # m3 OB per m3 coal
t_v = t / math.cos(a)               # vertical thickness of the seam
t_wall = t / math.sin(a + b)        # length of the wall line inside the seam (crosses at 75 deg)
k = 1 / math.tan(b) + 1 / math.tan(a)   # L = H * k, H = depth of the toe (wall meets the roof)
print("SR_v = %.2f m3/m3; vertical thickness = %.4f m; wall intercept in coal = %.4f m" % (SRv, t_v, t_wall))


def shoelace(pts):
    s = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def pit_areas(L):
    """OB and coal areas (per m of strike) of the pit with crest at x = -L; O at x = 0; y up, surface y = 0."""
    H = L / k                                   # toe depth on the roof
    C = (-L, 0.0)
    P = (-H / math.tan(a), -H)                  # toe on the roof
    O = (0.0, 0.0)
    ob = shoelace([C, P, O])
    # coal: roof from O to P, wall from P down to the floor, floor back up to the floor outcrop O'
    # wall direction from C (down to the right at 45 deg); floor is the roof shifted down by t_v
    # intersection of the wall with the floor: y = -(x + L) tan(b) and y = x tan(a) - t_v
    xf = (t_v - L * math.tan(b)) / (math.tan(a) + math.tan(b))
    Pf = (xf, xf * math.tan(a) - t_v)
    Of = (t_v / math.tan(a), 0.0)               # floor outcrop
    coal = shoelace([O, P, Pf, Of])
    return ob, coal


# 1) exact incremental (instantaneous) ratio: d(OB)/d(coal) as the pit grows
def incr_ratio(L, h=1e-3):
    ob1, c1 = pit_areas(L - h)
    ob2, c2 = pit_areas(L + h)
    return (ob2 - ob1) / (c2 - c1)


L_exact = SRv * t / math.sin(a)
print("exact slice: L = SR_v t / sin(dip) = %.4f m -> %.2f ; numerical dOB/dcoal at that L = %.4f m3/m3"
      % (L_exact, L_exact, incr_ratio(L_exact)))
CP = L_exact * math.sin(a) / math.sin(a + b)
print("   wall in OB CP = %.3f m, in coal %.3f m, ratio %.3f; toe depth %.3f m" % (CP, t_wall, CP / t_wall, L_exact / k))
print("   same as OB normal to seam at crest: L sin30 = %.2f m = %.2f x 12" % (L_exact * math.sin(a), SRv))
print("   same as horizontal section at surface: L / (t/sin dip) = %.3f" % (L_exact / (t / math.sin(a))))

# 2) catalogue of readings; flag those inside the key range 320-330
rows = []
CP6 = SRv * t                                           # OB along wall = SR x true thickness
rows.append(("OB along wall / true thickness (sine rule)", CP6 * math.sin(a + b) / math.sin(a)))
rows.append(("OB along wall / wall intercept in coal (exact)", SRv * t_wall * math.sin(a + b) / math.sin(a)))
rows.append(("vertical column at toe, vertical coal", SRv * t_v * k))
rows.append(("vertical OB at toe / true thickness", SRv * t * k))
rows.append(("vertical OB at crest / true thickness", SRv * t / math.tan(a)))
rows.append(("OB along wall / vertical thickness", SRv * t_v * math.sin(b) * k))
rows.append(("density ignored, vertical OB at toe / true thickness", SR * t * k))
rows.append(("density ignored, exact slice", SR * t / math.sin(a)))
rows.append(("density divided (7.09), exact slice", SR / rho * t / math.sin(a)))
rows.append(("OB along wall to floor / true thickness", (SRv * t - t_wall) * math.sin(a + b) / math.sin(a)))
for name, L in rows:
    flag = "IN KEY RANGE" if 320 <= L <= 330 else ""
    print("  %-55s L = %8.2f  ISR(exact) = %6.2f m3/m3 %s" % (name, L, incr_ratio(L), flag))

# 3) key-range reading in detail
L6 = CP6 * math.sin(a + b) / math.sin(a)
print("key reading: CP = %.1f m, H = %.3f m, L = %.4f m -> %.2f; its true last-slice ratio = %.3f m3/m3 = %.3f m3/t"
      % (CP6, CP6 * math.sin(b), L6, L6, incr_ratio(L6), incr_ratio(L6) / rho))
print("exact answer exceeds the key upper bound by %.2f m" % (L_exact - 330))
