# GATE 2022 MN GA Q4: 4x4 grid, hole at row 2, column 2 (from top-left); count squares not containing the hole
N = 4
hole = (1, 1)  # zero-based (row, col)
total = 0
without = 0
by_size = {}
for k in range(1, N + 1):
    for r in range(N - k + 1):
        for c in range(N - k + 1):
            total += 1
            contains = r <= hole[0] < r + k and c <= hole[1] < c + k
            if not contains:
                without += 1
                by_size[k] = by_size.get(k, 0) + 1
print("total squares =", total)
print("squares without the hole, by size:", by_size)
print("squares without the hole =", without, "; containing hole =", total - without)
