# Q55: p_fan + NVP = R Q^2 ; NVP = R*Qn^2 (fan stopped, same direction)
import math
p, Q, Qn = 450.0, 50.0, 10.0
R = p/(Q**2 - Qn**2)
print(f"R = {p}/({Q**2:.0f} - {Qn**2:.0f}) = {R:.4f} Ns2/m8, NVP = {R*Qn**2:.2f} Pa")
print(f"ignoring NVP: {p/Q**2:.4f}; NVP opposing: {p/(Q**2+Qn**2):.4f}")
Rd = 0.2372
nvp = Rd*Q**2 - p
print(f"option 0.2372: NVP needed = {nvp:.1f} Pa, fan-off flow would be {math.sqrt(nvp/Rd):.1f} m3/s (given 10)")
