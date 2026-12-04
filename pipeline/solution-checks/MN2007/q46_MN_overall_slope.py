# Q46: overall slope of 4 benches (toe of bottom to crest of top): 3 intermediate berms
import math
n, h, w, a = 4, 15.0, 50.0, 70.0
H = n*h
X_faces = n*h/math.tan(math.radians(a))
X = X_faces + (n-1)*w
ang = math.degrees(math.atan(H/X))
print(f"H = {H} m, horizontal of faces = {X_faces:.3f} m, berms = {(n-1)*w} m, X = {X:.3f} m")
print(f"overall slope = {ang:.2f} deg")
print(f"with 4 berms: {math.degrees(math.atan(H/(X_faces+n*w))):.2f} deg")
for opt in (15.45, 32.65, 36.25):
    print(f"option {opt} deg implies horizontal run {H/math.tan(math.radians(opt)):.1f} m")
