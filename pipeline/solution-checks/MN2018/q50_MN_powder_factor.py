# GATE 2018 MN Q50: powder factor per hole
B, S, H = 3.0, 4.0, 10.0
charge = 8.0 * 18.0
t = B * S * H * 2.5
print("charge =", charge, "kg ; rock =", t, "t ; PF =", round(t/charge, 5), "t/kg")
print("mistake 11 m charged:", round(t/(11*18), 4), " mistake height 11 m:", round(B*S*11*2.5/charge, 4))
