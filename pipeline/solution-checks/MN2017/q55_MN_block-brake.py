# GATE 2017 MN Q55: block brake on lever hinged at right end; pin 0.05 m above contact
M, r, mu = 2000.0, 0.5, 0.3
a_P, a_N, e = 1.75, 0.8, 0.05     # distances from hinge (m); e = pin height above friction line
F = M / r                          # friction force needed at rim
N = F / mu
# wheel turns clockwise: top surface moves towards the hinge, friction on block points to the hinge,
# acting 0.05 m below the pin -> its moment about the pin has the same sense as P.
P = (N*a_N - F*e) / a_P
print(f"friction F = {F:.2f} N, normal N = {N:.2f} N")
print(f"moments about hinge: N*0.8 = {N*a_N:.2f}, F*0.05 = {F*e:.2f}")
print(f"P = {P:.4f} N -> {P:.2f}")
print(f"mistake: offset ignored -> {N*a_N/a_P:.2f} N")
print(f"mistake: friction moment opposing P (anticlockwise wheel) -> {(N*a_N + F*e)/a_P:.2f} N")
print(f"mistake: N taken as M/r (no mu) -> {(F*a_N)/a_P:.2f} N")
