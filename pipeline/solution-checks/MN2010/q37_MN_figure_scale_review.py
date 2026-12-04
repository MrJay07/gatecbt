# GATE 2010 MN Q37 (review): can the face slopes be scaled from the figure?
# Pixel positions measured on public/bank/MN2010/MN2010-MN-Q37-1.webp (1515 x 618 px).
import math

# horizontal scale from the two printed widths
x_XY, x_coal_toe = 522, 729          # 30 m floor width
x_berm0, x_berm1 = 798.5, 936.5      # 20 m berm dimension line
hs30 = (x_coal_toe - x_XY) / 30
hs20 = (x_berm1 - x_berm0) / 20
print(f"horizontal scale: 30 m -> {hs30:.2f} px/m, 20 m -> {hs20:.2f} px/m")
# vertical scale from the printed thicknesses
y_top_ob, y_top_coal, y_floor = 216, 380, 490
print(f"vertical scale: OB 20 m -> {(y_top_coal - y_top_ob) / 20:.2f} px/m, coal 10 m -> {(y_floor - y_top_coal) / 10:.2f} px/m (not equal: figure not to scale)")
hs = (hs30 + hs20) / 2
# coal face: x = 793 at y = 382 to x = 731 at y = 484 (traced); OB face: x = 949 at y = 370 to x = 1193 at y = 210
coal_run = (793 - 731) / (484 - 382) * (y_floor - y_top_coal) / hs
ob_run = (1193 - 949) / (370 - 210) * (y_top_coal - y_top_ob) / hs
print(f"drawn face runs scaled horizontally: coal face {coal_run:.1f} m for 10 m, OB face {ob_run:.1f} m for 20 m")
print(f"drawn visual angles: coal {math.degrees(math.atan2(484 - 382, 793 - 731)):.0f} deg, OB {math.degrees(math.atan2(370 - 210, 1193 - 949)):.0f} deg")

def sr(a, b):
    coal = 10 * (30 + a / 2)
    ob = 20 * (30 + a + 20 + b / 2)
    return ob / (1.4 * coal)

print(f"SR with the scaled runs: {sr(coal_run, ob_run):.3f}  (no option)")
print(f"SR with both faces 1H:2V (a = 5, b = 10): {sr(5, 10):.4f} -> option D 2.64")
print(f"SR with vertical faces (lowest possible): {sr(0, 0):.3f} -> option A 2.32 unreachable")
for opt in (2.47, 2.56, 2.64):
    # equal face angle that gives each option
    lo, hi = 0.0, 2.0
    for _ in range(60):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if sr(10 * k, 20 * k) < opt else (lo, k)
    print(f"option {opt}: both faces at {math.degrees(math.atan(1 / k)):.1f} deg (cot = {k:.3f})")
