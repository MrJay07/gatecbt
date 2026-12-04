# GATE 2019 GA Q7: Rs 100000 split as x at 10% and y at 12%; interchanging rates gives Rs 120 less
from fractions import Fraction as F
T, loss = 100000, 120
# (0.10x + 0.12y) - (0.12x + 0.10y) = 0.02(y - x) = 120
diff = F(loss) / F(2, 100)
y = (T + diff) / 2
x = T - y
print(f"y - x = {diff}; x (10%) = {x}, y (12%) = {y}; ratio x:y = {x/1000}:{y/1000}")
p1 = F(10, 100) * x + F(12, 100) * y
p2 = F(12, 100) * x + F(10, 100) * y
print(f"profit original = {float(p1)}, interchanged = {float(p2)}, difference = {float(p1 - p2)}")
for a, b in [(9, 16), (11, 14), (37, 63)]:
    xx = F(T * a, a + b); yy = T - xx
    print(f"check {a}:{b} -> difference {float(F(2,100)*(yy-xx)):.2f}")
