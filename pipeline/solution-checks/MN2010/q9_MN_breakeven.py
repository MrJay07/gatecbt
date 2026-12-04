# GATE 2010 MN Q9: breakeven of cost a t^2 + b and revenue c t -> a t^2 - c t + b = 0
import math
a, b, c = 2.0, 3.0, 7.0   # arbitrary test constants
disc = c * c - 4 * a * b
for sign in (+1, -1):
    t = (c + sign * math.sqrt(disc)) / (2 * a)
    print(f"t = {t:.6f}; cost = {a*t*t + b:.6f}; revenue = {c*t:.6f}")
tC = (-c + math.sqrt(disc)) / (2 * a)
print(f"option C root t = {tC:.6f}; cost = {a*tC*tC + b:.6f}; revenue = {c*tC:.6f}")
