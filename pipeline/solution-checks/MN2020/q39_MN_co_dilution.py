# GATE 2020 MN Q39: air needed to dilute diesel exhaust CO
q = 60/1000.0          # m3/s of exhaust
Cg, Ca, Cp = 5000.0, 10.0, 50.0
Q_fresh = q*(Cg - Cp)/(Cp - Ca)
Q_total = Q_fresh + q
Q_simple = q*Cg/(Cp - Ca)
print("fresh air =", round(Q_fresh, 4), "->", f"{Q_fresh:.1f}")
print("total flow at loader (air + exhaust) =", round(Q_total, 4), "->", f"{Q_total:.1f}")
print("simplified q*Cg/(Cp-Ca) =", round(Q_simple, 4), "->", f"{Q_simple:.1f}")
print("check mixture ppm =", (q*Cg + Q_fresh*Ca)/(q + Q_fresh))
print("mistake, ignore intake CO:", f"{q*(Cg-Cp)/Cp:.1f}", "; use l/s as m3/s:", f"{60*(Cg-Cp)/(Cp-Ca):.1f}")
