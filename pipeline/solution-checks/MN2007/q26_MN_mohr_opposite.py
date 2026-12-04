# GATE 2007 MN Q26: point diametrically opposite P(10,3) on Mohr circle with centre C(6,0)
P = (10.0, 3.0); C = (6.0, 0.0)
Q = (2 * C[0] - P[0], 2 * C[1] - P[1])
R = ((P[0] - C[0])**2 + P[1]**2) ** 0.5
print("opposite point =", Q, " radius =", R)
print("sigma1, sigma3 =", C[0] + R, C[0] - R)
print("sum of normal stresses P+Q =", P[0] + Q[0], "(= 2 x centre)")
