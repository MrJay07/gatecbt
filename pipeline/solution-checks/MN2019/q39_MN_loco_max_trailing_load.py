# GATE 2019 MN Q39: maximum trailing mass of a 15 t loco up 1 in 100 with a = 0.05 m/s^2
g = 9.81
M_loco = 15000.0      # kg
mu_adh = 0.2
f_r = 0.01            # frictional (rolling) resistance coefficient
grade = 1 / 100       # sin(theta) ~ 1/100
a = 0.05
TE = mu_adh * M_loco * g                 # max tractive effort (adhesion-limited), N
per_kg = g * (f_r + grade) + a           # resistance per kg of train, N/kg
M_total = TE / per_kg
M_tubs = M_total - M_loco
print(f"adhesive pull = {TE:.1f} N ; resistance per kg = {per_kg:.4f} N/kg")
print(f"train mass = {M_total:.1f} kg ; trailing mass = {M_tubs:.1f} kg = {M_tubs/1000:.4f} t -> {M_tubs/1000:.1f}")
g2 = 9.8
print(f"with g = 9.8: {(mu_adh*M_loco*g2/(g2*(f_r+grade)+a) - M_loco)/1000:.4f} t")
# mistakes
print(f"mistake: not subtracting loco: {M_total/1000:.1f} t")
print(f"mistake: ignore acceleration: {(TE/(g*(f_r+grade)) - M_loco)/1000:.1f} t")
print(f"mistake: ignore gradient: {(TE/(g*f_r + a) - M_loco)/1000:.1f} t")
