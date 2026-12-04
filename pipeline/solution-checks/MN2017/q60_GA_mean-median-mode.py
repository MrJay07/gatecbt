# GATE 2017 GA Q60: 1,x,x,x,y,y,9,16,18 increasing; mean = median = 2 * mode
for x in range(1, 10):
    for y in range(x, 10):
        seq = [1, x, x, x, y, y, 9, 16, 18]
        if seq != sorted(seq): continue
        mean = sum(seq)/9; median = seq[4]
        if abs(mean - median) < 1e-12 and median == 2*x:
            print(f"x = {x}, y = {y}, mean = {mean}, median = {median}, mode = {x}")
