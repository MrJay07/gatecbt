# GATE 2015 MN Q65: starting acceleration of a dumper
m_t = 75.0
r = 1.250 / 2
RR = 260.0 * m_t            # N
T = 15000.0                 # N m
F = T / r
a = (F - RR) / (m_t * 1000)
print("tractive force, N =", F, " rolling resistance, N =", RR)
print("net force, N =", F - RR, " acceleration, m/s2 =", round(a, 5))
print("mistake - diameter as lever arm:", round((T / 1.25 - RR) / (m_t * 1000), 5))
print("mistake - ignoring rolling resistance:", round(F / (m_t * 1000), 5))
print("tractive force with diameter as lever arm, N =", T / 1.25)
