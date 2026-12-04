# GATE 2014 MN Q43 - NPV difference of two payment offers
i = 0.12
pv1 = 150.0
pv2 = 180.0 / (1 + i)**3
print("discount factor (1.12^3) =", round((1 + i)**3, 6))
print("PV of bid 2 =", round(pv2, 4), " difference =", round(pv1 - pv2, 4))
print("mistake, undiscounted:", 180 - 150, "; simple interest:", round(150 - 180 / (1 + 3 * i), 4))
