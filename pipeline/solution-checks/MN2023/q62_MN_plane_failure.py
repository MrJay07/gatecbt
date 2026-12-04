# Q62: plane failure, no tension crack, dry
import math
H, psi_f, psi_p, gam, c, phi = 20.0, 45.0, 30.0, 20.0, 30.0, 22.0
r = math.radians
Area = 0.5 * H ** 2 * (1 / math.tan(r(psi_p)) - 1 / math.tan(r(psi_f)))
W = gam * Area
A = H / math.sin(r(psi_p))
resist = c * A + W * math.cos(r(psi_p)) * math.tan(r(phi))
drive = W * math.sin(r(psi_p))
FS = resist / drive
print("wedge area =", round(Area, 4), "m2; W =", round(W, 3), "kN/m; joint length =", round(A, 3), "m")
print("cohesion =", round(c * A, 3), " friction =", round(W * math.cos(r(psi_p)) * math.tan(r(phi)), 3), " drive =", round(drive, 3))
print("FS =", round(FS, 5), "->", f"{FS:.2f}")
print("friction only:", round(math.tan(r(phi)) / math.tan(r(psi_p)), 4))
# common errors
W_full = gam * 0.5 * H ** 2 / math.tan(r(psi_p))
print("whole triangle under the joint as block: W =", round(W_full, 1), " FS =",
      round((c * A + W_full * math.cos(r(psi_p)) * math.tan(r(phi))) / (W_full * math.sin(r(psi_p))), 4))
print("face angle used in force terms: FS =",
      round((c * A + W * math.cos(r(psi_f)) * math.tan(r(phi))) / (W * math.sin(r(psi_f))), 4))
