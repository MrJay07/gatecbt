# GATE 2022 MN Q35 - Indian National AQI = maximum sub-index (min. 3 pollutants incl. PM2.5 or PM10)
sub = {"PM2.5": 180, "NO2": 96, "O3": 84}
print("AQI = max =", max(sub.values()))
print("mean (wrong) = %.2f, sum (wrong) = %d" % (sum(sub.values()) / 3, sum(sub.values())))
