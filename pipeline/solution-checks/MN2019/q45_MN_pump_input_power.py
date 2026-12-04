# GATE 2019 MN Q45: pump 3000 L in 2 min up a 1000 m pipe at 1 in 10; overall efficiency 70 %
import math
rho, g = 1000.0, 9.81
Q = 3.0 / 120.0              # m^3/s
H = 1000.0 / 10.0            # 1 in 10 along the pipe -> 100 m lift
eta = 0.70
Pw = rho * g * Q * H
Pin = Pw / eta
print(f"Q = {Q:.4f} m^3/s ; H = {H:.1f} m")
print(f"water power = {Pw/1000:.4f} kW ; input = {Pin/1000:.4f} kW -> {Pin/1000:.1f}")
H2 = 1000.0 * math.sin(math.atan(0.1))
print(f"if 1 in 10 is read as tan: H = {H2:.4f} m, input = {rho*g*Q*H2/eta/1000:.4f} kW")
print(f"with g = 9.8: {rho*9.8*Q*H/eta/1000:.4f} kW")
print(f"mistake: multiply by efficiency: {Pw*eta/1000:.4f} kW")
print(f"mistake: Q per minute used as per second: {rho*g*(3.0/2)*H/eta/1000:.1f} kW")
