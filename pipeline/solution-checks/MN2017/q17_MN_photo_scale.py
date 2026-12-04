# Q17 (MN2017): scale of vertical photo S = f/(H - h)
f = 0.15      # m
H = 4400.0    # m
h = 40.0      # m
S = f / (H - h)
print(f"S = 0.15/(4400 - 40) = 1/{1/S:.2f}")
print(f"ignoring hill height: 1/{H/f:.2f}")
print(f"using H + h: 1/{(H+h)/f:.2f}")
# Distractor checks
print(f"option B (1/7267): matches f = {4360/7267*100:.1f} cm; ratio 29067/7267 = {29066.67/7267:.3f}")
print(f"option D (1/9688): matches f = {4360/9688*100:.1f} cm; ratio 29067/9688 = {29066.67/9688:.3f}")
print(f"option C (1/29050): needs H - h = {29050*0.15:.1f} m")
