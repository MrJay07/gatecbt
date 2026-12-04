# GATE 2016 GA Q9: a [] b = ab + (a + b); identity x with a [] x = a for all a
op = lambda a, b: a * b + (a + b)
for x in (0, 1, 2, 10):
    print(x, [op(a, x) for a in (-3, 0, 2.5, 7)], "identity" if all(op(a, x) == a for a in (-3, 0, 2.5, 7)) else "")
# algebra: ax + a + x = a  ->  x(a + 1) = 0 for every a  ->  x = 0
