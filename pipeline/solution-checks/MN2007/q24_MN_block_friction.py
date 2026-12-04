# GATE 2007 MN Q24: push P at 3-4-5 slope (downward) on a 50 kg block, mu_s = 0.5
W, mu = 50.0, 0.5
c, s = 4 / 5, 3 / 5
P_push = mu * W / (c - mu * s)
print("sliding, P pushing down at slope 3:4 ->", P_push, "kg")
print("check: horizontal", c * P_push, " friction limit", mu * (W + s * P_push))
print("if P pulled upward at same slope ->", mu * W / (c + mu * s))
print("horizontal push ->", mu * W)
print("ignoring vertical component of P ->", mu * W / c)
# tipping about the front lower edge (not part of intended solution: no dimensions given)
h_over_b = 245 / 166   # measured from the sketch, pixels
P_tip = W * 0.5 / (c * h_over_b - s)
print(f"sketch h/b = {h_over_b:.3f}; tipping would need P = {P_tip:.1f} kg if drawn to scale")
