# GATE 2015 MN Q30: Le Chatelier's rule for the LEL of a combustible mixture
p = {"CH4": 75.0, "C2H6": 15.0, "H2": 10.0}
L = {"CH4": 5.0, "C2H6": 3.3, "H2": 4.2}
terms = {k: p[k] / L[k] for k in p}
for k, v in terms.items():
    print(f"{k}: {p[k]}/{L[k]} = {v:.5f}")
s = sum(terms.values())
print(f"sum = {s:.5f}; LEL mix = 100/sum = {100/s:.4f} %")
print(f"mistake (weighted average of limits): {sum(p[k]*L[k] for k in p)/100:.4f} %")
