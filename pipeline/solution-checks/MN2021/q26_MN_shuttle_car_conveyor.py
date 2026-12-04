# GATE 2021 MN Q26 - shuttle-car production vs belt capacity
n_cars, cap, fill, trips = 6, 10.0, 0.80, 7
prod_tph = n_cars * cap * fill * trips
A, v, rho = 0.09, 1.1, 1.2
belt_tph = A * v * rho * 3600
print("production = %.2f t/h" % prod_tph)
print("belt capacity = %.2f t/h" % belt_tph)
print("ratio = %.2f %%" % (100 * prod_tph / belt_tph))
print("without 80%% fill: %.2f %%" % (100 * n_cars * cap * trips / belt_tph))
