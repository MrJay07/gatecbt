# GATE 2024 MN Q48: tacheometric distances and line AB
import math
K, C = 100, 0
def hd(s, th):
    t = math.radians(th)
    return K * s * math.cos(t)**2 + C * math.cos(t)
sA = 2.2 - 1.2; sB = 1.6 - 0.8
DA = hd(sA, 8); DB = hd(sB, 3)
ang = 205 - 145
AB = math.sqrt(DA**2 + DB**2 - 2 * DA * DB * math.cos(math.radians(ang)))
print(f"s_A = {sA:.1f}, D_PA = {DA:.4f} m")
print(f"s_B = {sB:.1f}, D_PB = {DB:.4f} m")
print(f"angle APB = {ang} deg")
print(f"AB = {AB:.4f} m -> {AB:.2f}")
DA0, DB0 = K*sA, K*sB
print(f"mistake (no cos^2): {math.sqrt(DA0**2+DB0**2-2*DA0*DB0*0.5):.2f}")
DA1 = K*sA*math.cos(math.radians(8)); DB1 = K*sB*math.cos(math.radians(3))
print(f"mistake (cos instead of cos^2): {math.sqrt(DA1**2+DB1**2-2*DA1*DB1*0.5):.2f}")
print(f"DA^2 = {DA**2:.2f}, DB^2 = {DB**2:.2f}, 2 DA DB cos60 = {2*DA*DB*0.5:.2f}, AB^2 = {AB**2:.2f}")
