# GATE 2024 MN Q46: series-parallel belt reliability
import math
R = math.exp(-350 / 700)
par = 1 - (1 - R)**2
sys = par * par
print(f"R(belt, 350 h) = {R:.6f}")
print(f"parallel pair = {par:.6f}")
print(f"system = {sys:.6f} -> {sys:.2f}")
print(f"mistake all four in series = {R**4:.4f}; all four in parallel = {1-(1-R)**4:.4f}")
