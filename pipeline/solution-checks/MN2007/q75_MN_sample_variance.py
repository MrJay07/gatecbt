# GATE 2007 MN Q75: unbiased (n-1) variance of alumina and silica
import statistics as st
al = [46, 42, 45, 43, 44]
si = [1, 5, 2, 4, 3]
for name, x in (("alumina", al), ("silica", si)):
    m = sum(x) / len(x)
    ss = sum((xi - m) ** 2 for xi in x)
    print("%s: mean = %.1f, SS = %.1f, s^2 (n-1) = %.2f, population (n) = %.2f" % (name, m, ss, st.variance(x), st.pvariance(x)))
