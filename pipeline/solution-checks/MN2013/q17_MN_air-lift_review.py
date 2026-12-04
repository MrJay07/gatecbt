# GATE 2013 MN Q17 (review) - head of one standard atmosphere, and why a real air-lift is not capped by it
p_atm, rho_w, g = 101325.0, 1000.0, 9.81
h_atm = p_atm / (rho_w * g)
print(f"one atmosphere as water head = {p_atm:.0f}/({rho_w:.0f} x {g}) = {h_atm:.3f} m")
# Air-lift balance at the air-injection point (losses ignored): rho_w g S = rho_m g (S + H)  ->  H = S (rho_w/rho_m - 1)
for S, ratio in ((20.0, 0.5), (20.0, 0.4)):
    H = S * (1 / ratio - 1)
    print(f"submergence S = {S:.0f} m, mixture density = {ratio} x water: lift above static level H = {H:.1f} m")
