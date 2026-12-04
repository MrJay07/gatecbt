# GATE 2023 MN Q32: critical panel width scales with depth (constant angle of draw)
import math

h1, w1 = 200.0, 150.0
h2 = 300.0
tan_g = w1 / (2 * h1)
gamma = math.degrees(math.atan(tan_g))
w2 = 2 * h2 * tan_g
print(f"tan(angle of draw) = {w1}/(2*{h1}) = {tan_g:.4f}, angle of draw = {gamma:.2f} deg")
print(f"critical width at {h2} m = 2*{h2}*{tan_g:.4f} = {w2:.1f} m (W/h = {w1 / h1:.2f})")
print(f"wrong: inverse proportion {w1 * h1 / h2:.1f} m; add depth increase {w1 + (h2 - h1):.1f} m")
