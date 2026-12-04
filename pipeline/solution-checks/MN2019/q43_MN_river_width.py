# GATE 2019 MN Q43: river width from bearings AC = 42 deg, BC = 335 deg, AB = 150 m (A west, B east)
import math
AB = 150.0
angA = 90 - 42            # between AB (bearing 90) and AC (bearing 42)
angB = 335 - 270          # between BA (bearing 270) and BC (bearing 335)
angC = 180 - angA - angB
cotA = 1 / math.tan(math.radians(angA)); cotB = 1 / math.tan(math.radians(angB))
w = AB / (cotA + cotB)
AC = AB * math.sin(math.radians(angB)) / math.sin(math.radians(angC))
print(f"angle A = {angA}, angle B = {angB}, angle C = {angC}")
print(f"cot A = {cotA:.6f}, cot B = {cotB:.6f}")
print(f"width = 150/(cotA + cotB) = {w:.4f} m -> {w:.2f}")
print(f"check via sine rule: AC = {AC:.4f}, width = AC sin A = {AC*math.sin(math.radians(angA)):.4f}")
# mistake: using bearings 42 and 25 directly as angles with AB
cA = 1/math.tan(math.radians(42)); cB = 1/math.tan(math.radians(25))
print(f"mistake: using 42 and 25 deg as base angles: {AB/(cA+cB):.4f}")
