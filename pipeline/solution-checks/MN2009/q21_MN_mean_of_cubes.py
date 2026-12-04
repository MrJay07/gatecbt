# GATE 2009 MN Q21: mean of the cubes of the first n natural numbers
from fractions import Fraction as F
opts = {
    "A": lambda n: F(n * (n + 1) ** 2, 4),
    "B": lambda n: F(n * (n + 1) * (n + 2), 8),
    "C": lambda n: F(n ** 4 + 1, n),
    "D": lambda n: F(n ** 3, 4),
}
for n in (1, 2, 3, 5, 10):
    mean = F(sum(k ** 3 for k in range(1, n + 1)), n)
    row = ", ".join(f"{o}={float(fn(n)):g}" for o, fn in opts.items())
    print(f"n={n}: sum={sum(k**3 for k in range(1,n+1))}, mean={float(mean):g} | {row}")
