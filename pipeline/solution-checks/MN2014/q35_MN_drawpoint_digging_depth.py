# GATE 2014 MN Q35 - digging depth at a sublevel caving drawpoint
import math
H, phi = 3.0, 35.0
toe = H / math.tan(math.radians(phi))
rup = H * math.tan(math.radians(45 - phi / 2))
print("H cot(phi) =", round(toe, 4))
print("H tan(45 - phi/2) =", round(rup, 4))
print("y =", round(toe - rup, 4))
