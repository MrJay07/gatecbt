# GATE 2020 MN Q39 (review): CO dilution, fresh-air and total-flow readings
q, Cg, Ca, Cp = 60/1000, 5000, 10, 50
Q_fresh = q*(Cg - Cp)/(Cp - Ca)
Q_total = q*(Cg - Ca)/(Cp - Ca)      # = Q_fresh + q
Q_short = q*Cg/(Cp - Ca)
print(f"fresh air Q = {Q_fresh:.4f} -> {Q_fresh:.1f} ; total flow Q + q = {Q_total:.4f} (= {Q_fresh+q:.4f}) -> {Q_total:.1f} ; shortcut = {Q_short:.4f} -> {Q_short:.1f}")
print("mix check (ppm):", (q*Cg + Q_fresh*Ca)/(q + Q_fresh))
for name, val in (("fresh", Q_fresh), ("total", Q_total), ("shortcut", Q_short)):
    r = round(val, 1)
    print(f"{name}: display {r} in key 7.2-7.7: {7.2 <= r <= 7.7}")
print(f"mistakes: ignore intake CO {q*(Cg-Cp)/Cp:.2f} ; ignore intake CO with shortcut {q*Cg/Cp:.2f} ; 60 l/s read as 60 m3/s {60*(Cg-Cp)/(Cp-Ca):.1f}")
