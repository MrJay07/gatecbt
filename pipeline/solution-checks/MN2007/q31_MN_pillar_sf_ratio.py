# Q31: SF = S/sigma_p; S = S1 h^a w^b; sigma_p = gamma*D*((w+B)/w)^2 (tributary area)
# numeric spot-check of SF1/SF2 = (h1/h2)^a * (D2/D1)
S1, a, b, gamma, w, B = 6.0, -0.66, 0.46, 0.025, 20.0, 5.0
h1, h2, D1, D2 = 3.0, 4.5, 150.0, 250.0
def SF(h, D):
    S = S1 * h**a * w**b
    sp = gamma*D*((w+B)/w)**2
    return S/sp
ratio = SF(h1, D1)/SF(h2, D2)
formula = (h1/h2)**a * (D2/D1)
print(f"SF1/SF2 direct = {ratio:.6f}")
print(f"(h1/h2)^a * D2/D1 = {formula:.6f}")
print(f"(h2/h1)^a * D1/D2 = {(h2/h1)**a*(D1/D2):.6f}")
