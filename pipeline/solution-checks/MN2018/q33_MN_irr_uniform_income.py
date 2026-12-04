# GATE 2018 MN Q33: -10 + R[(1.1)^-2 + (1.1)^-3 + (1.1)^-4] = 0
i = 0.10
f = [(1+i)**-n for n in (2, 3, 4)]
print("discount factors:", [round(v, 6) for v in f], " sum =", round(sum(f), 6))
R = 10 / sum(f)
print("R =", round(R, 6), "crore")
# check NPV at 10% is zero
print("NPV check:", round(-10 + R*sum(f), 10))
# mistakes
print("mistake years 1-3:", round(10/sum((1+i)**-n for n in (1, 2, 3)), 4))
print("mistake no discounting:", round(10/3, 4))
print("mistake 10*1.1^4/3 type? future value spread:", round(10*(1+i)**4/3, 4))
