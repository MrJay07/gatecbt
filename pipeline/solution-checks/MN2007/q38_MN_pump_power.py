# Q38: pump brake power = rho g Q H / eta
Q, eta = 0.060, 0.80
H = 80 + 4 + 10
for g in (9.81, 10.0):
    P = 1000*g*Q*H/eta/1000
    print(f"g = {g}: H = {H} m, water power = {1000*g*Q*H/1000:.2f} kW, brake power = {P:.2f} kW")
print(f"H=90 (no suction), g=10: {10*Q*90/eta:.2f} kW")
print(f"H=84 (no friction), g=10: {10*Q*84/eta:.2f} kW")
print(f"option 57.55 implies efficiency {1000*9.81*Q*H/1000/57.55:.3f} (g=9.81) / {10*Q*H/57.55:.3f} (g=10)")
