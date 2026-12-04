# GATE 2011 MN Q3: lim x->0 (sqrt(1+x) - sqrt(1-x))/x
from math import sqrt
for x in (1e-1, 1e-3, 1e-6):
    print(f"x={x:g}: {(sqrt(1+x)-sqrt(1-x))/x:.8f}")
# rationalised form 2/(sqrt(1+x)+sqrt(1-x)) at x=0
print("limit = 2/(1+1) =", 2/(1+1))
