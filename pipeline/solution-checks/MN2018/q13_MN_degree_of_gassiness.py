# GATE 2018 MN Q13: degree of gassiness (CMR classification)
production = 1000.0   # t/day
emission = 14000.0    # m3/day of inflammable gas
pct = 0.14            # % in general body of air
rate = emission / production
print("emission rate =", rate, "m3 per tonne")
if rate > 10:
    deg = "III"
elif pct > 0.1 or rate > 1:
    deg = "II"
else:
    deg = "I"
print("percentage in general body =", pct, "-> Degree", deg)
