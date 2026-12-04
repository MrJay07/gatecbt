# GATE 2022 MN Q47 - AN required for 100 L fuel oil, 3 NH4NO3 + CH2 -> 7 H2O + CO2 + 3 N2
m_fo = 0.100 * 850.0   # kg
for label, H, C, N, O in [("integer masses", 1, 12, 14, 16), ("IUPAC masses", 1.008, 12.011, 14.007, 15.999)]:
    M_an = 2 * N + 4 * H + 3 * O
    M_ch2 = C + 2 * H
    m_an = m_fo * 3 * M_an / M_ch2
    print("%s: M_AN = %.3f, M_CH2 = %.3f, AN = %.4f kg -> %.2f, FO%% = %.2f"
          % (label, M_an, M_ch2, m_an, m_an, 100 * m_fo / (m_fo + m_an)))
print("fuel oil mass = %.1f kg" % m_fo)
print("mistake 1:1 molar -> %.2f kg; 94.5/5.5 mass split -> %.2f kg" % (m_fo * 80 / 14, m_fo * 94.5 / 5.5))
