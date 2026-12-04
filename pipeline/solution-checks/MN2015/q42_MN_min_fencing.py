# GATE 2015 MN Q42: minimum fencing for a 3 x 2 plot layout
import math
A = 20000.0
# fencing = 3 horizontal lines of length L + 4 vertical lines of length W
L = math.sqrt(4 * A / 3)
W = A / L
print("L, m =", round(L, 4), " W, m =", round(W, 4))
print("fence length, m =", round(3 * L + 4 * W, 4))
# brute-force check
best = min((3 * x + 4 * A / x, x) for x in [i / 100 for i in range(1000, 50000)])
print("brute-force min at L =", best[1], " length =", round(best[0], 4))
print("mistake - 4 lines of L and 3 of W: L =", round(math.sqrt(3 * A / 4), 4))
print("mistake - square field: L =", round(math.sqrt(A), 4))
