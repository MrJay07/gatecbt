# GATE 2022 MN Q52 - pump motor input power
rho, g, Qh, Hs, hf, eta = 1020.0, 9.81, 250.0, 150.0, 15.0, 0.68
Q = Qh / 3600
H = Hs + hf
Pw = rho * g * Q * H
P = Pw / eta
print("Q = %.6f m3/s, H = %.1f m" % (Q, H))
print("water power = %.3f kW, input = %.4f kW -> %.2f" % (Pw / 1e3, P / 1e3, P / 1e3))
print("mistakes: no head loss -> %.2f; no efficiency -> %.2f; rho=1000 -> %.2f"
      % (rho*g*Q*Hs/eta/1e3, Pw/1e3, 1000*g*Q*H/eta/1e3))
