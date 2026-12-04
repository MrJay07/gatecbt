# GATE 2018 MN Q48: 2-D section stripping ratio, vertical orebody 20 m wide
import math
H, b, slope, rho = 60.0, 20.0, 45.0, 2.5
top = b + 2 * H / math.tan(math.radians(slope))
pit = (b + top) / 2 * H
ore = 20.0 * H
waste = pit - ore
print("top width =", round(top, 4), " pit area =", round(pit, 4), " ore area =", ore, " waste area =", round(waste, 4))
print("ore t per m =", ore*rho, " SR =", round(waste/(ore*rho), 5), "m3/t ; volumetric =", round(waste/ore, 4))
print("mistake total pit volume / ore t:", round(pit/(ore*rho), 4))
