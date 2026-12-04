# GATE 2020 MN Q43: moment of water force in a tension crack about the slip-circle centre
import math
R, z = 30.0, 6.0
for gw in (9.81, 10.0, 9.8):
    V = 0.5*gw*z*z
    yO = R*math.cos(math.radians(45))     # height of O above the crack bottom
    arm = yO - z/3
    M = V*arm
    print(f"gamma_w={gw}: V = {V:.4f} kN/m; O height = {yO:.4f} m; arm = {arm:.4f} m; M = {M:.4f} -> {M:.1f} kN-m")
gw = 9.81; V = 0.5*gw*z*z; yO = R*math.cos(math.radians(45))
print("mistake, arm to crack bottom:", f"{V*yO:.1f}", "; force at z/2:", f"{V*(yO - z/2):.1f}", "; arm = R:", f"{V*R:.1f}")
