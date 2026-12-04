# GATE 2025 MN Q47 (review) - overall pit slope angle, 5 benches of 8 m, face angle 70 deg
# Key 23.00 to 37.00 covers every reading below.
import math
n, h, alpha = 5, 8.0, 70.0
face = h / math.tan(math.radians(alpha))
H = n * h
print(f"one face projection = {face:.4f} m, five faces = {n * face:.4f} m, height = {H:.0f} m")
for label, widths in (("all five widths", 24 + 4 * 10), ("toe-crest, 24 m inside", 24 + 3 * 10), ("toe-crest, 24 m outside", 4 * 10)):
    horiz = widths + n * face
    print(f"{label:26s}: widths = {widths} m, horizontal = {horiz:.4f} m, angle = {math.degrees(math.atan(H / horiz)):.4f} deg")
print(f"mistake, faces ignored (64 m): {math.degrees(math.atan(H / 64)):.4f} deg")
wrong_face = h * math.tan(math.radians(alpha))
print(f"mistake, face projection as h*tan(70) = {wrong_face:.4f} m: angle = {math.degrees(math.atan(H / (64 + n * wrong_face))):.4f} deg")
