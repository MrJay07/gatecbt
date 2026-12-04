# GATE 2020 GA Q5: (sum of first 2n naturals) - (sum of first n odd naturals)
for n in range(1, 8):
    s2n = sum(range(1, 2 * n + 1))
    sodd = sum(2 * k - 1 for k in range(1, n + 1))
    d = s2n - sodd
    print(f"n={n}: sum(1..2n)={s2n}, sum of first n odd={sodd}, difference={d}, "
          f"n^2-n={n*n-n}, n^2+n={n*n+n}, 2n^2-n={2*n*n-n}, 2n^2+n={2*n*n+n}")
