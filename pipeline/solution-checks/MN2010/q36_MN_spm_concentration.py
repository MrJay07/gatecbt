# GATE 2010 MN Q36: high-volume sampler, 8 h, flow 1.5 -> 1.3 m3/min, filter 2.30 -> 2.65 g
q_mean = (1.5 + 1.3) / 2
t_min = 8 * 60
V = q_mean * t_min
m_ug = (2.65 - 2.30) * 1e6
print("mean flow =", q_mean, "m3/min; volume =", round(V, 1), "m3; mass =", round(m_ug), "ug")
print("SPM =", round(m_ug / V, 1), "ug/m3")
print("using 1.5 only:", round(m_ug / (1.5 * t_min), 1), "; using 1.3 only:", round(m_ug / (1.3 * t_min), 1))
