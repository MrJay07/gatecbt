# GATE 2022 MN Q11: lim_{x->0} ((1-x)^n - 1)/x = -n
for n in (2, 3, 5, 7.5):
    vals = [((1 - x) ** n - 1) / x for x in (1e-4, -1e-4, 1e-7)]
    print(f"n={n}: values at x=1e-4, -1e-4, 1e-7 -> {[round(v, 5) for v in vals]}  (-n = {-n})")
