# GATE 2018 MN Q40: tributary-area pillar stress, square pillars
gamma, H = 28e-3, 200.0           # MN/m3, m
C, B = 30.0, 4.0
w = C - B
sv = gamma * H
sp = sv * (C / w)**2
print("sigma_v =", sv, "MPa ; pillar width =", w, "m ; (C/w)^2 =", round((C/w)**2, 6))
print("pillar stress =", round(sp, 5), "MPa ; FoS =", round(9.32/sp, 5))
print("mistake (C/w) not squared:", round(9.32/(sv*C/w), 4), " mistake no tributary:", round(9.32/sv, 4))
