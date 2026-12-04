# Review check, GATE 2015 MN Q57 (key 1.88 to 1.92)
f = lambda x: 0.25*(1-3*x)
F = lambda x: 0.25*(x - 1.5*x*x)          # antiderivative
P = lambda a, b: F(b) - F(a)
print("total integral on [-2,2]:", P(-2, 2))
print("f(1/3) =", f(1/3), " f(2) =", f(2), " f(-2) =", f(-2))
print("integral of f over (1/3, 2]:", P(1/3, 2), "(negative 'probability')")
c = 2*0.95
print("c =", c, " P(-c<X<c) =", P(-c, c))
print("P(X>c) =", P(c, 2), " P(X<-c) =", P(-2, -c))
