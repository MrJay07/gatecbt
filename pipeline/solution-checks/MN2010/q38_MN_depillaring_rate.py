# GATE 2010 MN Q38: depillar 32 square pillars (25 m x 25 m x 3 m) within 6-month incubation period
n, side, h, rho, rec = 32, 25.0, 3.0, 1.4, 0.75
days = 6 * 25
coal_in_pillars = n * side * side * h * rho
extractable = coal_in_pillars * rec
print("coal in pillars =", coal_in_pillars, "t; extractable at 75% =", extractable, "t")
print("working days =", days, "; required output =", extractable / days, "t/day")
print("ignoring extraction ratio:", coal_in_pillars / days, "t/day")
print("30 days/month:", round(extractable / 180, 1), "t/day")
