# GATE 2019 GA Q3: hour hand turned 225 degrees; hour hand moves 360 deg in 12 h
rate = 360 / 12            # degrees per hour
t = 225 / rate
print(f"hour-hand rate = {rate} deg/h; time = 225/{rate} = {t} h = {int(t)} h {round((t-int(t))*60)} min")
for opt, hrs in zip("ABCD", [3.75, 4.25, 8.5, 7.5]):
    print(f"({opt}) {hrs} h -> hour hand turns {hrs*rate} deg")
