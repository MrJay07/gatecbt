# Q43: static pressure regain by an evasee on an exhausting fan
import math
d, Q, ps, ratio, eta, g = 0.60, 4.0, -97.5, 4.0, 0.60, 9.81
A = math.pi * d ** 2 / 4
v1 = Q / A
v2 = v1 / ratio
for rho in (1.2, 1.18):
    VP1 = rho * v1 ** 2 / 2 / g     # mm w.g.
    VP2 = rho * v2 ** 2 / 2 / g
    regain = eta * (VP1 - VP2)
    print(f"rho={rho}: A={A:.5f} m2 v1={v1:.4f} m/s VP1={VP1:.3f} mm VP2={VP2:.3f} mm regain={regain:.3f} mm "
          f"new ps={ps + regain:.3f} mm ; sign error gives {ps - regain:.3f}")
