# GATE 2018 MN Q30: CMR minimum air at last ventilation connection
persons_largest = max(110, 130, 120)
output = 400
q_persons = 6.0 * persons_largest
q_output = 2.5 * output
print("6 x", persons_largest, "=", q_persons, "m3/min ; 2.5 x", output, "=", q_output, "m3/min")
print("required = larger =", max(q_persons, q_output))
print("distractors: 2.5 x 360 =", 2.5*360, " 6 x 400 =", 6*400)
