# GATE 2014 MN Q24 - CMR 1957 minimum air at last ventilation connection of a district
persons = [220, 200, 192]
output = 520.0  # t/day
by_persons = 6.0 * max(persons)
by_output = 2.5 * output
print("6 m3/min x largest shift", max(persons), "=", by_persons)
print("2.5 m3/min x daily output", output, "=", by_output)
print("required (larger) =", max(by_persons, by_output))
print("mistake, all three shifts:", 6.0 * sum(persons))
print("mistake, adding both criteria:", by_persons + by_output)
