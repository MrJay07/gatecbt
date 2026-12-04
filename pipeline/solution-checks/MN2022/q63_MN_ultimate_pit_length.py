# GATE 2022 MN Q63 - ultimate pit width L for a dipping seam from an instantaneous stripping ratio
import math
t, dip, slope, SR, rho = 12.0, 30.0, 45.0, 10.0, 1.41
a, b = math.radians(dip), math.radians(slope)
SRv = SR * rho   # m3 of OB per m3 of coal
print("volumetric limit = %.2f m3/m3" % SRv)
# (1) final slice parallel to the pit wall: SR = (wall length in OB)/(wall length in coal)
#     OB length CP = L sin(dip)/sin(dip+slope); coal length = t/sin(dip+slope)  -> SR = L sin(dip)/t
L1 = SRv * t / math.sin(a)
CP = L1 * math.sin(a) / math.sin(a + b)
coal_len = t / math.sin(a + b)
H1 = CP * math.sin(b)
print("slice method: L = %.4f m -> %.2f ; wall in OB = %.3f m, wall in coal = %.3f m, ratio = %.3f, pit depth to seam = %.3f m"
      % (L1, L1, CP, coal_len, CP / coal_len, H1))
# same as the vertical OB/coal column at the crest
print("check: vertical column at crest: OB = %.3f m, coal (vertical) = %.3f m, ratio = %.3f"
      % (L1 * math.tan(a), t / math.cos(a), L1 * math.tan(a) / (t / math.cos(a))))
# (2) vertical OB/coal column at the toe (where wall meets the seam), then project the 45 deg batter to surface
H2 = SRv * t / math.cos(a)
L2 = H2 / math.tan(b) + H2 / math.tan(a)
print("toe-column method: depth = %.4f m, L = %.4f m -> %.2f" % (H2, L2, L2))
# common mistakes
H3 = SRv * t
print("true thickness vs vertical OB at toe: depth = %.2f m, L = %.2f m" % (H3, H3 / math.tan(b) + H3 / math.tan(a)))
print("density ignored (10 m3/m3), slice method: L = %.2f m" % (SR * t / math.sin(a)))
print("toe-column pit: actual last-slice ratio = %.2f m3/m3 = %.2f m3/t" % (L2 * math.sin(a) / t, L2 * math.sin(a) / t / rho))
