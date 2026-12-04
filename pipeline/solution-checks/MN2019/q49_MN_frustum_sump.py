# GATE 2019 MN Q49: inverted frustum sump, bottom dia 100 m, top dia 200 m, depth 6 m; filled to 2 m
import math
r_b, r_t, Ht, h0 = 50.0, 100.0, 6.0, 2.0
inflow = 500.0  # m^3/h
r0 = r_b + (r_t - r_b) * h0 / Ht
def frustum(r1, r2, h):
    return math.pi * h / 3 * (r1*r1 + r1*r2 + r2*r2)
V_total = frustum(r_b, r_t, Ht)
V_filled = frustum(r_b, r0, h0)
V_rem = frustum(r0, r_t, Ht - h0)
t_h = V_rem / inflow
print(f"radius at 2 m = {r0:.4f} m")
print(f"V_total = {V_total:.2f} m^3 ; V(0-2 m) = {V_filled:.2f} ; V(2-6 m) = {V_rem:.2f} (check {V_total-V_filled:.2f})")
print(f"time = {t_h:.3f} h = {t_h/24:.4f} days -> {t_h/24:.1f}")
# mistakes
print(f"mistake: volume proportional to height (4/6 of total): {V_total*4/6/inflow/24:.3f} days")
print(f"mistake: diameters taken as radii: {frustum(2*r0, 2*r_t, 4)/inflow/24:.3f} days")
print(f"mistake: whole sump filled from empty: {V_total/inflow/24:.3f} days")
