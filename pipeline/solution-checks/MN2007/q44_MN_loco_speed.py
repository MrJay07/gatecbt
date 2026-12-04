# Q44: max drawbar pull = mu*W; speed = output power / pull
m, P, mu, eta, g = 12000.0, 60000.0, 0.25, 0.80, 9.81
F = mu*m*g
v = eta*P/F
print(f"adhesive pull = {F:.0f} N, output power = {eta*P:.0f} W, v = {v:.4f} m/s")
print(f"without gear efficiency: {P/F:.4f} m/s")
print(f"g=10: {eta*P/(mu*m*10):.4f} m/s")
print(f"option 2.548 = P/(eta*F) = {P/(eta*F):.4f}; option 2.448 implies pull {eta*P/2.448:.0f} N")
