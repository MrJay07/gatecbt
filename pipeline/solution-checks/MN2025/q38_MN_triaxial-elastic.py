# GATE 2025 MN Q38 - E and Poisson's ratio from triaxial strains (total strains, sigma3 = 10, sigma1 = 50 MPa)
s1, s3 = 50.0, 10.0
ea, ev = 4.2e-3, 2.0e-3
# ea = (s1 - 2 nu s3)/E ; ev = (1 - 2 nu)(s1 + 2 s3)/E
# => ea*(1-2nu)*(s1+2s3) = ev*(s1 - 2 nu s3)
I1 = s1 + 2 * s3
nu = (ea * I1 - ev * s1) / (2 * ea * I1 - 2 * ev * s3)
E = (s1 - 2 * nu * s3) / ea
print("I1 =", I1)
print("nu =", round(nu, 5))
print("E (MPa) =", round(E, 2), " E (GPa) =", round(E / 1000, 3))
print("check ev =", (1 - 2 * nu) * I1 / E)
# wrong approaches
print("deviator/ea (GPa) =", round((s1 - s3) / ea / 1000, 3))
print("s1/ea (GPa) =", round(s1 / ea / 1000, 3))
print("nu from ev = ea(1-2nu):", round((1 - ev / ea) / 2, 4))
# strains predicted by each option (E in GPa, nu)
for lab, (Eg, n) in {"A": (5.11, 0.35), "B": (10.22, 0.35), "C": (5.11, 0.17), "D": (10.22, 0.17)}.items():
    Em = Eg * 1000
    print(lab, "ea =", round((s1 - 2 * n * s3) / Em * 1e3, 3), "e-3", " ev =", round((1 - 2 * n) * I1 / Em * 1e3, 3), "e-3")
