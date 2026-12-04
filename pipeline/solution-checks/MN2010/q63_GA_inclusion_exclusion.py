# GATE 2010 GA Q63: integers 1..5000 divisible by neither 3 nor 4
N = 5000
by3, by4, by12 = N // 3, N // 4, N // 12
print("div by 3 =", by3, "; by 4 =", by4, "; by 12 =", by12)
print("neither =", N - by3 - by4 + by12)
print("brute force =", sum(1 for k in range(1, N + 1) if k % 3 and k % 4))
print("wrong (no add-back) =", N - by3 - by4)
