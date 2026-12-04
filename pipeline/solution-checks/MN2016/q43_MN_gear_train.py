# GATE 2016 MN Q43 - compound gear train: 1-2 mesh, 3 on shaft of 2, 3-4 mesh, 5 on shaft of 4, 5-6 mesh
T = {1: 30, 2: 45, 3: 15, 4: 20, 5: 10, 6: 30}
n1 = 600.0
n2 = n1 * T[1] / T[2]; n3 = n2
n4 = n3 * T[3] / T[4]; n5 = n4
n6 = n5 * T[5] / T[6]
print("n2 = n3 = %.2f, n4 = n5 = %.2f, n6 = %.2f rpm" % (n2, n4, n6))
print("mistake - inverted ratios: %.1f rpm" % (n1 * T[2] / T[1] * T[4] / T[3] * T[6] / T[5]))
