# GATE 2018 MN Q47: dead-weight roof bolting FoS
W = 1.2 * 1.2 * 1.5 * 2.25
print("rock load per bolt =", round(W, 4), "t ; FoS =", round(7.5 / W, 5))
print("mistake per m2 only (no 1.44 m2 tributary area):", round(7.5/(1.5*2.25), 4))
print("mistake one 1.2 m side only:", round(7.5/(1.2*1.5*2.25), 4))
