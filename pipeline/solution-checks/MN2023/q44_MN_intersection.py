# Q44: intersection of rays from A(0,200) at WCB 67 deg and B(300,200) at WCB 35 deg
import math
EA, NA, EB, NB = 0.0, 200.0, 300.0, 200.0
a, b = math.radians(67), math.radians(35)
# EA + t sin a = EB + s sin b ; NA + t cos a = NB + s cos b
import numpy as np
M = np.array([[math.sin(a), -math.sin(b)], [math.cos(a), -math.cos(b)]])
t, s = np.linalg.solve(M, [EB - EA, NB - NA])
EO = EA + t * math.sin(a); NO = NA + t * math.cos(a)
print("AO =", round(t, 4), " BO =", round(s, 4))
print("E_O =", round(EO, 4), " N_O =", round(NO, 4))
print("check from B: E =", round(EB + s * math.sin(b), 4), " N =", round(NB + s * math.cos(b), 4))
# formula: cot form
EO2 = (EA * (1 / math.tan(a)) - EB * (1 / math.tan(b)) + (NB - NA)) / (1 / math.tan(a) - 1 / math.tan(b))
print("closed form E_O =", round(EO2, 4))
