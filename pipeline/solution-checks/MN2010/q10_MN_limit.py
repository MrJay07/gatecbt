# GATE 2010 MN Q10: lim x->1 (1 - x^(-1/3)) / (1 - x^(-2/3))
f = lambda x: (1 - x ** (-1 / 3)) / (1 - x ** (-2 / 3))
for h in (1e-2, 1e-4, 1e-6):
    print(f"x = 1+{h}: {f(1 + h):.8f}; x = 1-{h}: {f(1 - h):.8f}")
print("closed form 1/(1+u) at u = 1:", 1 / (1 + 1))
