# GATE 2020 MN Q30: conveyor belt maximum tension from power and Euler's capstan ratio
import math
P, v, mu, theta = 60e3, 3.0, 0.2, math.pi
Te = P / v                    # effective tension T1 - T2
k = math.exp(mu * theta)      # T1/T2
T1 = Te * k / (k - 1)
T2 = T1 - Te
print("Te =", Te/1e3, "kN; e^(mu theta) =", round(k, 5))
print("T1 =", round(T1/1e3, 4), "kN; T2 =", round(T2/1e3, 4), "kN")
for name, t1 in {"A": 21.7, "B": 61.7, "C": 82.9, "D": 42.9}.items():
    t2 = t1 - Te/1e3
    print(f"option {name}: T1/T2 implied = {t1/t2:.3f}")
print("mistake, P/v only (Te):", Te/1e3, "kN")
