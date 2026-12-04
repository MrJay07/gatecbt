# GATE 2018 MN Q51: arc along equator between 55E and 25W
import math
dlon = 55 + 25
d = 6400 * math.radians(dlon)
print("dlon =", dlon, "deg ; distance =", round(d, 4), "km")
print("mistake 30 deg:", round(6400*math.radians(30), 4), " chord:", round(2*6400*math.sin(math.radians(dlon/2)), 4))
