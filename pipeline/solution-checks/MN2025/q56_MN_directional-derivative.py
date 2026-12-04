# GATE 2025 MN Q56 - directional derivative of f = 4x^2 + 8y^2 + 9z^2 at (3,4,5) along 2i - 3j + 4k
import math
x, y, z = 3, 4, 5
grad = (8 * x, 16 * y, 18 * z)
b = (2, -3, 4)
nb = math.sqrt(sum(c * c for c in b))
dot = sum(g * c for g, c in zip(grad, b))
print("grad f =", grad, " |b| =", round(nb, 5), " grad.b =", dot)
print("directional derivative =", round(dot / nb, 5))
print("mistake: not normalising b:", dot)
print("mistake: |grad f| =", round(math.sqrt(sum(g * g for g in grad)), 4))
