# Q36: control-chart rules for fixed carbon
data = [49, 51, 56, 20, 46, 48, 47, 49, 45, 41, 42, 40]
mean, three_sigma = 40.0, 15.0
s = three_sigma / 3
UCL, LCL = mean + three_sigma, mean - three_sigma
print("sigma =", s, " limits:", LCL, "to", UCL, " 1-sigma band:", mean - s, "to", mean + s)
print("Rule 2 violators:", [x for x in data if x > UCL or x < LCL])
for i in range(len(data) - 4):
    w = data[i:i + 5]
    up = sum(1 for x in w if x > mean + s)
    dn = sum(1 for x in w if x < mean - s)
    if up >= 4 or dn >= 4:
        print("Rule 1 window", i + 1, "-", i + 5, w, "above:", up, "below:", dn)
