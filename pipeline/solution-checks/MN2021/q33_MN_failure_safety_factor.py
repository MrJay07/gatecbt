# GATE 2021 MN Q33 - safety factor against sigma1 = 4 sigma3 + 28
def s1f(s3): return 4 * s3 + 28
for name, (s3, s1) in {"A": (10, 90), "B": (40, 160)}.items():
    sf = s1f(s3) / s1
    print("%s: strength sigma1f = %d MPa, SF = %d/%d = %.4f, reciprocal = %.4f" % (name, s1f(s3), s1f(s3), s1, sf, 1 / sf))
