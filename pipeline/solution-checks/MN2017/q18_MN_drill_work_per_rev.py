# Q18 (MN2017): thrust work per revolution = thrust x penetration per revolution
F = 6.75e3     # N
N = 180.0      # rev/min
PR = 0.15      # m/min
pen_per_rev = PR / N
W = F * pen_per_rev
print(f"penetration per rev = 0.15/180 = {pen_per_rev:.6e} m")
print(f"work per rev = 6750 x {pen_per_rev:.6e} = {W:.4f} N m")
print(f"thrust power = F*PR = {F*PR/60:.4f} W")
print(f"mistake: F*PR (per min) = {F*PR:.2f}; F*PR*N = {F*PR*N:.1f}")
