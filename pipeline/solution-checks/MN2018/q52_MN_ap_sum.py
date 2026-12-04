# GATE 2018 MN Q52: 5 + 10 + ... + 500
n = (500 - 5)//5 + 1
S = n * (5 + 500) // 2
print("n =", n, " S =", S, " check:", sum(range(5, 501, 5)))
print("mistake n/2(2a + n d):", 100/2*(2*5 + 100*5), " mistake n = 99:", 99*505/2)
