# GATE 2015 MN Q60: K from ratio of boundary tangential stresses (Kirsch)
from fractions import Fraction
# A (side wall): sigma_t = p(3 - K); B (crown): sigma_t = p(3K - 1)
# (3 - K) = 3 (3K - 1)  ->  10K = 6
K = Fraction(6, 10)
print("K =", K, "=", float(K))
print("sigma_A/p =", float(3 - K), " sigma_B/p =", float(3 * K - 1), " ratio =", float((3 - K) / (3 * K - 1)))
# mistake: swapping A and B -> (3K - 1) = 3(3 - K) -> K = 10/6
print("mistake - A and B swapped: K =", round(10 / 6, 4))
