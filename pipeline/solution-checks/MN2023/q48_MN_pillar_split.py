# Q48: ratio of safety factors, half pillar vs original square pillar
h = 3.0
def S(w, l):
    return 0.64 + 0.54 * w / h - 0.18 * w ** 2 / (l * h)
trib = 35.0 * 35.0
# original
w0 = l0 = 30.0
S0 = S(w0, l0); s0 = trib / (w0 * l0)
# half pillar: (30 - 5)/2 = 12.5 m wide, 30 m long
w1, l1 = (30 - 5) / 2, 30.0
S1 = S(w1, l1); s1 = (trib / 2) / (w1 * l1)
FS0, FS1 = S0 / s0, S1 / s1
print("original: strength factor =", round(S0, 4), " stress factor =", round(s0, 5), " FS/(S1/p) =", round(FS0, 5))
print("half    : strength factor =", round(S1, 4), " stress factor =", round(s1, 5), " FS/(S1/p) =", round(FS1, 5))
print("ratio =", round(FS1 / FS0, 5), "->", f"{FS1 / FS0:.2f}")
print("strength ratio only =", round(S1 / S0, 4))
print("half width 15 m (ignoring 5 m cut):", round((S(15, 30) / ((trib / 2) / 450)) / FS0, 4))
