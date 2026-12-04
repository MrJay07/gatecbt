# GATE 2024 GA Q4: sum of first 20 odd numbers divided by 20^2
s = sum(2 * k - 1 for k in range(1, 21))
print("sum =", s, " n^2 =", 20**2, " ratio =", s / 20**2)
