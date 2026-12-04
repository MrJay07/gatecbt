# GATE 2021 GA Q6: O at origin, x = East, y = North
import math
O = (0, 0)
P = (O[0] + 3, O[1] - 4)        # 3 E then 4 S
Q = (P[0], P[1] + 8)            # 8 units North of P
print(f"P = {P}, Q = {Q}")
print(f"|QO| = {math.hypot(Q[0]-O[0], Q[1]-O[1])}")
# intermediate legs (not needed): if the NE leg is exactly 45 deg and must reach x = 6
t = 6 - P[0]
X = (P[0] + t, P[1] + t)
print(f"exact-45 deg NE leg from P to x=6 ends at {X}; an exact NW leg from there back to x=3 ends at {(X[0]-3, X[1]+3)}")
print(f"reading 'point 6 E of O' as (6,0): P->(6,0) bearing dx,dy = (3,4); (6,0)->Q dx,dy = {(Q[0]-6, Q[1]-0)}")
