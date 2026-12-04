# GATE 2010 MN Q46: rifle bar pitch 1 turn in 760 mm, stroke 60 mm, 2000 blows/min
stroke, pitch, bpm = 60.0, 760.0, 2000
turn_per_blow = stroke / pitch
print("rotation per blow =", round(turn_per_blow, 5), "rev =", round(turn_per_blow * 360, 2), "deg")
print("rpm =", round(bpm * turn_per_blow, 2))
