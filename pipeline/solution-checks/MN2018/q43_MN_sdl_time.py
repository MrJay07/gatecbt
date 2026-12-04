# GATE 2018 MN Q43: SDL loading time per shift
import math
coal = 5 * 4 * 3 * 1.2 * 0.8      # t
trips = coal / 1.0
t = trips * 6 / 60
print("coal per shift =", round(coal, 4), "t ; trips =", round(trips, 4), " ; time =", round(t, 4), "h")
print("whole trips overall:", math.ceil(trips), "->", math.ceil(trips)*6/60, "h ; whole trips per blast:", 5*math.ceil(coal/5), "->", 5*math.ceil(coal/5)*6/60, "h")
print("mistake one blast only:", round(coal/5*6/60, 4))
