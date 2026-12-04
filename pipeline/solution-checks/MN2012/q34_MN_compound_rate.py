# GATE 2012 MN Q34: Rs 10,000 grows to Rs 20,000 in 6 years, annual compounding
r = 2 ** (1 / 6) - 1
print("r = 2^(1/6) - 1 =", round(r * 100, 4), "%")
print("check: 10000*(1+r)^6 =", round(10000 * (1 + r) ** 6, 2))
print("simple interest rate: (20000-10000)/(10000*6) =", round(100 / 6, 3), "%")
for x in (8.75, 10.50, 12.25, 16.6):
    print("FV at", x, "% =", round(10000 * (1 + x / 100) ** 6, 1))
