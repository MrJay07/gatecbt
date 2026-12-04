# GATE 2010 GA Q60: Rs 1000 at 10% compound for 2 years, then 12% simple for 5 years
A2 = 1000 * 1.10 ** 2
final = A2 * (1 + 0.12 * 5)
print("after 2 years =", round(A2, 2), "; final =", round(final, 2))
print("wrong: simple interest on 1000 only:", round(A2 + 1000 * 0.12 * 5, 2), "; 10% simple for 2 y then:", round(1200 * 1.6, 2))
