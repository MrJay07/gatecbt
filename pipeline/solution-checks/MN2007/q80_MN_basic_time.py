# GATE 2007 MN Q80: basic (normal) time = observed time x rating
obs, rating = 18.0, 90.0
bt = obs * rating / 100
print("basic time = %.2f min" % bt)
print("wrong (divide by rating): %.2f min" % (obs / (rating / 100)))
