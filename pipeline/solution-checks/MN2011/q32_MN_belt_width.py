# GATE 2011 MN Q32: flat belt, triangular load section, base 0.8 B, height B/4
from math import sqrt
cap_tph, rho, v = 400.0, 1.0, 3.0
Qv = cap_tph/rho/3600          # m3/s
A = Qv/v                       # m2
# A = 1/2 * 0.8B * 0.25B = 0.1 B^2
B = sqrt(A/0.1)
print(f"Qv = {Qv:.6f} m3/s, A = {A:.6f} m2, B = {B*1000:.1f} mm")
print(f"mistake: rectangle 0.8B x 0.25B -> {sqrt(A/0.2)*1000:.0f} mm ; full width as base -> {sqrt(A/0.125)*1000:.0f} mm")
for Bopt in (1.109, 0.909, 0.709, 0.609):
    Aopt = 0.1*Bopt**2
    print(f"option B = {Bopt*1000:.0f} mm: area = {Aopt:.5f} m2 -> capacity = {Aopt*v*3600*rho:.0f} t/h")
