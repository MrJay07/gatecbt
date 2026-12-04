# GATE 2022 MN Q59 - ice pellets needed to deliver 250 US gpm of water at 7 C
gpm, gpm_per_lps = 250.0, 15.85
Lf, c, Tw, Tm = 334.0, 4.18, 20.0, 7.0
m_tot = gpm / gpm_per_lps          # kg/s (1 L = 1 kg)
q_ice = Lf + c * (Tm - 0)          # kJ per kg ice: melt + warm to 7 C
q_w = c * (Tw - Tm)                # kJ per kg water cooled 20 -> 7
frac = q_w / (q_w + q_ice)
m_ice = m_tot * frac
print("total flow = %.5f kg/s" % m_tot)
print("heat absorbed per kg ice = %.2f kJ, released per kg water = %.2f kJ" % (q_ice, q_w))
print("ice fraction = %.6f, ice = %.5f kg/s = %.4f t/h -> %.2f" % (frac, m_ice, m_ice * 3.6, m_ice * 3.6))
print("mistakes: 250 gpm taken as warm water -> %.2f t/h; melted ice not warmed -> %.2f t/h"
      % (m_tot * q_w / q_ice * 3.6, m_tot * q_w / (q_w + Lf) * 3.6))
