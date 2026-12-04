# GATE 2024 GA Q3: p*q intended, p/q computed; |p/q - pq|/(pq) = |1/q^2 - 1| = 0.80
import math
for q2 in (1 / 0.2, 1 / 1.8):   # 1/q^2 = 0.2 (answer too small) or 1.8 (answer too large)
    q = math.sqrt(q2)
    err = abs(1 / q**2 - 1) * 100
    print(f"q^2 = {q2:.4f}, q = {q:.4f}, % error = {err:.1f}")
print(f"sqrt(5) = {math.sqrt(5):.4f}")
for name, q in [("A 5", 5), ("B sqrt2", math.sqrt(2)), ("C 2", 2), ("D sqrt5", math.sqrt(5))]:
    print(name, f"error = {abs(1/q**2 - 1)*100:.1f} %")
