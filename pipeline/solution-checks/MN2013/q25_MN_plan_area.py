# GATE 2013 MN Q25: ground area from planimeter area, scale 1:2000
scale = 2000
a_cm2 = 58.0
m_per_cm = scale / 100
A = a_cm2 * m_per_cm**2
print(f"1 cm = {m_per_cm} m, 1 cm^2 = {m_per_cm**2} m^2")
print(f"A = {a_cm2} x {m_per_cm**2} = {A:.0f} m^2")
print(f"linear scale only: {a_cm2*m_per_cm:.0f}")
