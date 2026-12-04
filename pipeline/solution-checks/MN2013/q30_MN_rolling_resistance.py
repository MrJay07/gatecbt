# GATE 2013 MN Q30: specific rolling resistance from a run-down test
import math
g, m_t, h, s1, s2 = 9.81, 2.0, 3.0, 45.0, 85.0
PE = m_t * 1000 * g * h
r = PE / (m_t * (s1 + s2))
print(f"potential energy = {PE:.1f} J")
print(f"r = {PE:.1f} / ({m_t} t x {s1+s2:.0f} m) = {r:.4f} N/t")
# normal force on the incline is m g cos(theta)
th = math.asin(h / s1)
r2 = 1000 * g * h / (s1 * math.cos(th) + s2)
print(f"incline angle = {math.degrees(th):.4f} deg, cos = {math.cos(th):.5f}")
print(f"with cos correction: r = {r2:.4f} N/t")
print(f"wrong: horizontal 85 m only: {1000*g*h/s2:.4f} N/t")
print(f"wrong: per car not per tonne: {PE/(s1+s2):.4f} N")
print(f"wrong: incline 45 m only: {1000*g*h/s1:.4f} N/t")
