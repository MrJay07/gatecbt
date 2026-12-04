# GATE 2012 MN Q40: length and azimuth from departure and latitude
import math
dep, lat = 225.520, 388.835
L = math.hypot(dep, lat)
az = math.degrees(math.atan2(dep, lat))
print("L =", round(L, 3), "m; azimuth =", round(az, 3), "deg")
print("mistake: L = dep + lat =", round(dep + lat, 3), "m")
