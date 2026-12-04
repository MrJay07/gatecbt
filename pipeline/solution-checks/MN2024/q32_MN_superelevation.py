# GATE 2024 MN Q32: e = G v^2/(g R)  ->  v = sqrt(e g R / G)
import math
e, G, R = 0.1, 1.6, 300.0
for g in (9.81, 9.8):
    v = math.sqrt(e * g * R / G)
    print(f"g = {g}: v = {v:.4f} m/s -> {v:.2f}  ({v*3.6:.2f} km/h)")
th = math.asin(e / G)
v2 = math.sqrt(9.81 * R * math.tan(th))
print(f"using sin(theta) = e/G and tan(theta): v = {v2:.4f}")
print(f"forgetting the square root: {e*9.81*R/G:.2f}; G/e swapped: {math.sqrt(G*9.81*R/e):.2f}")
