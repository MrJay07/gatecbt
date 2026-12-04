# GATE 2017 MN Q38: tributary-area pillar stress, find gallery width for FS 1.3
import math
H, gamma = 300, 25e3        # m, N/m3
wo = 35.0                   # pillar centre-to-centre, m
S, FS = 14.0, 1.3           # MPa
sv = gamma * H / 1e6        # MPa
sp_allow = S / FS
wp = wo * math.sqrt(sv / sp_allow)
B = wo - wp
print(f"vertical stress = {sv:.3f} MPa, allowable pillar stress = {sp_allow:.4f} MPa")
print(f"pillar width = {wp:.4f} m, gallery width = {B:.4f} m -> {B:.2f}")
print(f"check FS = {S / (sv * (wo/wp)**2):.4f}")
# mistakes
wp2 = wo * (sv / sp_allow)          # linear instead of square-root
print(f"mistake: linear ratio -> gallery = {wo - wp2:.2f} m")
wp3 = wo * math.sqrt(sv / S)        # no safety factor
print(f"mistake: no FS -> gallery = {wo - wp3:.2f} m")
