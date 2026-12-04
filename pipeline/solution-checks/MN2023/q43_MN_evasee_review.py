# Q43 review: evasee on an exhausting fan -- which sign does the regain take?
import math
d, Q, ps, ratio, eta, g = 0.60, 4.0, -97.5, 4.0, 0.60, 9.81
A1 = math.pi * d ** 2 / 4
v1 = Q / A1
v2 = v1 / ratio
print(f"A1 = {A1:.4f} m2, v1 = {v1:.3f} m/s, v2 = {v2:.3f} m/s")
for rho in (1.18, 1.2):
    VP1 = rho * v1 ** 2 / (2 * g)       # mm w.g. (1 mm w.g. = 9.81 Pa)
    VP2 = rho * v2 ** 2 / (2 * g)
    regain = eta * (VP1 - VP2)
    print(f"rho={rho}: VP1={VP1:.3f} VP2={VP2:.3f} regain={regain:.3f} mm")
    print(f"   same fan, suction deepens: {ps - regain:.2f}   (option A -104.26)")
    print(f"   same flow, fan needs less : {ps + regain:.2f}   (option C -90.73)")
# regain implied by the options
print("regain implied by A:", round(-97.5 - (-104.26), 2), " by C:", round(-90.73 - (-97.5), 2))
print("change implied by B:", round(-99.13 - (-97.5), 2), " by D:", round(-80.6 - (-97.5), 2))
# pressure balance check with rho = 1.18: same fan total pressure, flow held for comparison
rho = 1.18
VP1 = rho * v1 ** 2 / (2 * g); VP2 = VP1 / ratio ** 2
regain = eta * (VP1 - VP2)
p_out_before = 0.0                 # fan discharges straight to atmosphere
p_out_after = -regain              # evasee inlet static (outlet of evasee at atmosphere)
dp_fan = p_out_before - ps         # static rise across the fan, unchanged
print(f"fan static rise = {dp_fan:.2f} mm; outlet static with evasee = {p_out_after:.2f} mm;"
      f" inlet static = {p_out_after - dp_fan:.2f} mm")
