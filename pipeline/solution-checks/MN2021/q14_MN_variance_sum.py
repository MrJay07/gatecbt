# GATE 2021 MN Q14: Var(X+Y) for independent X, Y (exact check with two independent discrete variables)
from fractions import Fraction as F
from itertools import product
X = {1: F(1,2), 4: F(1,2)}            # pmf of X
Y = {0: F(1,3), 2: F(1,3), 9: F(1,3)}  # pmf of Y
def var(pmf):
    m = sum(k*p for k, p in pmf.items()); return sum((k-m)**2*p for k, p in pmf.items())
S = {}
for (x, px), (y, py) in product(X.items(), Y.items()):
    S[x+y] = S.get(x+y, 0) + px*py      # independence: joint = product
mx = sum(k*p for k,p in X.items()); my = sum(k*p for k,p in Y.items())
cov = sum((x-mx)*(y-my)*px*py for (x,px),(y,py) in product(X.items(), Y.items()))
print(f"Var X = {var(X)}, Var Y = {var(Y)}, Cov = {cov}")
print(f"Var(X+Y) = {var(S)}, Var X + Var Y = {var(X)+var(Y)}")
