# Q49: spool pushed up a 20 deg incline, sliding without rotation
import math
m, g, th = 100.0, 9.81, math.radians(20)
muA, muB = 0.15, 0.45
W = m * g
# blade contact B on the line through the centre parallel to the incline:
# N_B along incline, friction F_B normal to incline (towards road),
# moment about centre: F_B = F_A = muA*N_A
NA = W * math.cos(th) / (1 - muA)
FA = muA * NA
NB = W * math.sin(th) + FA
print("W =", W, "N; W sin20 =", round(W * math.sin(th), 3), "; W cos20 =", round(W * math.cos(th), 3))
print("N_A =", round(NA, 3), " F_A = F_B =", round(FA, 3), " N_B =", round(NB, 3), "->", f"{NB:.1f}")
print("check F_B <= muB*N_B:", round(FA, 2), "<=", round(muB * NB, 2), "; required mu at B =", round(FA / NB, 4))
# common errors
print("ignoring friction at B: N_B =", round(W * math.sin(th) + muA * W * math.cos(th), 3))
NB_lim = (W * math.sin(th) + muA * W * math.cos(th)) / (1 - muA * muB)
print("taking F_B = 0.45 N_B (no moment check): N_B =", round(NB_lim, 3))
print("ignoring all friction: N_B =", round(W * math.sin(th), 3))
