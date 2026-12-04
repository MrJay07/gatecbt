# GATE 2014 MN Q5: convert 5 deg 15' 25" to time (360 deg = 24 h, 15 deg = 1 h)
deg = 5 + 15 / 60 + 25 / 3600
sec_time = deg * 3600 / 15          # 1 deg = 4 min = 240 s
h = int(sec_time // 3600)
m = int((sec_time - 3600 * h) // 60)
s = sec_time - 3600 * h - 60 * m
print("angle in degrees =", round(deg, 6))
print("time in seconds =", round(sec_time, 4))
print("time = %dh %dmin %.2fs" % (h, m, s))
print("term by term: 5 deg ->", 5 * 4, "min; 15' ->", 15 * 4 / 60, "min; 25\" ->", round(25 * 4 / 60, 4), "s")
