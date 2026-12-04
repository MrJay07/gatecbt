# GATE 2008 MN Q71: 5 kg block on table (mu = 0.2) between hanging 5 kg (left) and 10 kg (right)
g = 1.0   # work in units of g
m_left, m_table, m_right, mu = 5, 5, 10, 0.2
F = mu * m_table * g
drive = m_right * g - m_left * g - F
a = drive / (m_left + m_table + m_right)
print(f"friction = {F} g, net driving force = {drive} g, total mass = {m_left+m_table+m_right} kg")
print(f"a = {a} g = g/{1/a:.0f}")
print(f"(no friction: a = {(m_right-m_left)/20} g = g/{20/(m_right-m_left):.0f})")
