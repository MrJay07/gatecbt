# GATE 2024 MN Q60: nominal rate from real rate and inflation (Fisher)
r, f = 0.14, 0.055
n = (1 + r) * (1 + f) - 1
print(f"nominal = {n*100:.4f} % -> {n*100:.2f}")
print(f"mistake (simple addition) = {(r+f)*100:.2f} %")
