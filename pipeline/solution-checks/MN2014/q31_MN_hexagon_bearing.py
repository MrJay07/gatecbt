# GATE 2014 MN Q31 - bearing of BC in a regular hexagon
import math
ab = 180 - (50 + 10 / 60)  # S50 10' E as WCB
print("WCB of AB (deg) =", ab, "=", int(ab), "deg", round((ab % 1) * 60), "min")
for turn in (-60, +60):
    bc = (ab + turn) % 360
    east = math.sin(math.radians(bc))
    print("turn", turn, "-> WCB of BC =", int(bc), "deg", round((bc % 1) * 60), "min ; easting sign:", "+" if east > 0 else "-")
