# GATE 2024 GA Q5: g/(450-g) = (360-g)/g  ->  g^2 = (450-g)(360-g)  ->  810 g = 162000
g = 450 * 360 / (450 + 360)
print("g =", g)
print("VIII girls:boys =", g, ":", 450 - g, "=", g / (450 - g))
print("IX   boys:girls =", 360 - g, ":", g, "=", (360 - g) / g)
for o in (150, 200, 250, 175):
    print(o, "check:", o / (450 - o), (360 - o) / o)
