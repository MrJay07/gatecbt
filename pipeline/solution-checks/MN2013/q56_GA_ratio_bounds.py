# GATE 2013 GA Q56: range of X/Y for 3<=X<=5, 8<=Y<=11
from fractions import Fraction as F
corners = [F(x, y) for x in (3, 5) for y in (8, 11)]
lo, hi = min(corners), max(corners)
print("corner ratios:", [str(c) for c in corners])
print(f"min X/Y = {lo} = {float(lo):.4f}, max X/Y = {hi} = {float(hi):.4f}")
opts = {"A": (F(3, 5), F(8, 5)), "B": (F(3, 11), F(5, 8)), "C": (F(3, 11), F(8, 5)), "D": (F(3, 5), F(8, 11))}
for k, (a, b) in opts.items():
    print(f"{k}: [{a}, {b}] contains the whole range: {a <= lo and hi <= b}; exact range: {a == lo and b == hi}")
