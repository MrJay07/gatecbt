# Q65: number of stages of a multistage (turbine) pump
import math
D, N, beta, Vf, eta_m, H = 0.35, 1200, math.radians(30), 2.0, 0.8, 300.0
g = 9.81
u2 = math.pi * D * N / 60
Vw2 = u2 - Vf / math.tan(beta)
He = u2 * Vw2 / g
Hm = eta_m * He
n = H / Hm
print("u2 =", round(u2, 4), "m/s; Vw2 =", round(Vw2, 4), "m/s; Euler head =", round(He, 4), "m; manometric head =", round(Hm, 4), "m")
print("stages =", round(n, 4), "-> ceil", math.ceil(n))
Vw2b = u2 - Vf * math.tan(beta)
print("angle taken from radial: stages =", round(H / (eta_m * u2 * Vw2b / g), 3))
print("no slip correction (Vw2=u2):", round(H / (eta_m * u2 * u2 / g), 3))
print("without manometric efficiency:", round(H / He, 3))
