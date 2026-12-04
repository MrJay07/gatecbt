# GATE 2011 MN Q46 - series-parallel escape route reliability
A, B, C, D, E, F = 0.9, 0.8, 0.7, 0.8, 0.7, 0.9
BD, CE = B * D, C * E
par = 1 - (1 - BD) * (1 - CE)
R = A * par * F
print("BD =", BD, " CE =", CE, " parallel =", round(par, 5), " system =", round(R, 5))
print("all in series =", round(A*B*C*D*E*F, 5), "; parallel of single elements:", round(A*(1-(1-B)*(1-C))*(1-(1-D)*(1-E))*F, 5))
print("route B-D only:", round(A*B*D*F, 5), "; route C-E only:", round(A*C*E*F, 5), "; without F:", round(A*par, 5))
print("parallel reliability needed for 0.77:", round(0.77/(A*F), 5))
