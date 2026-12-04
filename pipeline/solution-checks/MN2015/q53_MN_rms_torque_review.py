# Review check, GATE 2015 MN Q53 (key 106 to 113)
import math
seg = [(200, 10), (120, 30), (20, 20), (0, 10)]
s = sum(T*T*t for T, t in seg)
print("sum T^2 t =", s)
print("rms over 70 s       :", math.sqrt(s/70))
print("rest excluded (60 s):", math.sqrt(s/60))
print("0-80 s window       :", math.sqrt((s + 200**2*10)/80))
print("mean torque         :", sum(T*t for T, t in seg)/70)
