# GATE 2014 GA Q8: revenue per kg of Item 1 vs Item 4 from two pie charts
Q_total_t = 5e5          # tonnes (5 lakh)
R_total = 250e7          # rupees (250 crore)
q1, q4 = 0.11, 0.22      # export quantity shares
r1, r4 = 0.12, 0.06      # revenue shares
per_kg_1 = r1 * R_total / (q1 * Q_total_t * 1000)
per_kg_4 = r4 * R_total / (q4 * Q_total_t * 1000)
print("Item 1: Rs/kg =", round(per_kg_1, 4))
print("Item 4: Rs/kg =", round(per_kg_4, 4))
print("ratio =", round(per_kg_1 / per_kg_4, 6))
print("mistake (revenue shares only) 12:6 =", r1 / r4, "; (quantity shares only) 11:22 =", q1 / q4)
