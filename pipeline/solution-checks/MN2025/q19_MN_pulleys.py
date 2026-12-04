# GATE 2025 MN Q19: fixed pulley carries 100 kg on one side; other side holds axle of pulley 2;
# rope over pulley 2: m1 on left, right side passes under pulley 3 to the ceiling; m2 hangs from pulley 3
g = 9.81
T1 = 100 * g          # rope over fixed pulley
T2 = T1 / 2           # pulley 2 (massless) hangs from T1, rope over it has tension T2 on both sides
m1 = T2 / g
m2 = 2 * T2 / g       # pulley 3 supported by two runs of the same rope
print(f"T1 = {T1:.2f} N, T2 = {T2:.2f} N, m1 = {m1:.1f} kg, m2 = {m2:.1f} kg")
