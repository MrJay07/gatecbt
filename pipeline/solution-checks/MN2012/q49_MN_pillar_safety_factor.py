# GATE 2012 MN Q48-49: square pillars 30 m centres, 4 m galleries, depth 100 m
c2c, g, H, gam, S = 30.0, 4.0, 100.0, 26.0, 4500.0
wp = c2c - g
e = 1 - (wp / c2c) ** 2
sv = gam * H
sp = sv / (1 - e)
print("pillar width =", wp, "m; extraction ratio e =", round(e, 4))
print("sigma_v =", sv, "kPa; pillar stress =", round(sp, 2), "kPa; FS =", round(S / sp, 4))
print("mistake: pillar 30 m solid, centres 34 m: e =", round(1 - (30 / 34) ** 2, 4))
print("mistake: FS = S/sigma_v =", round(S / sv, 4))
print("mistake: linear ratio, pillar stress = sigma_v*30/26 -> FS =", round(S / (sv * c2c / wp), 4))
