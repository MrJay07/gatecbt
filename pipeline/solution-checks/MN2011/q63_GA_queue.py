# GATE 2011 GA Q63 - minimum children in the queue
best = None
for total in range(1, 60):
    for n in range(1, total + 1):
        if n - 1 != 3: continue
        for m in range(1, total + 1):
            if abs(m - n) - 1 != 8: continue
            for l in range(1, total + 1):
                if abs(l - m) - 1 != 5: continue
                if total - l != 21: continue
                if best is None or total < best[0]:
                    best = (total, l, m, n)
print("minimum total, L, M, N positions =", best)
