# GATE 2018 MN Q42: tubs per set in direct rope haulage
L, v = 1500.0, 7.5*1000/60       # m, m/min
t_one = L / v
cycle = 2*t_one + 2 + 2
trips = 7*60 / cycle
tubs = 180 / trips
print("speed =", v, "m/min ; one-way =", t_one, "min ; cycle =", cycle, "min ; trips =", trips, " ; tubs/set =", tubs)
print("mistake one-way only:", round(180/(420/(t_one+4)), 4), " mistake one set change:", round(180/(420/(2*t_one+2)), 4))
print("one-way 12 + 4 min = 16 min cycle -> trips", 420/16, "-> tubs", round(180/(420/16), 4))
