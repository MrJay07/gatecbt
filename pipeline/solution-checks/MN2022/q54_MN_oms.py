# GATE 2022 MN Q54 - OMS of a bord-and-pillar development panel
w, h, pull, faces, rho, men = 4.4, 2.5, 1.2, 12, 1.5, 330
t_round = w * h * pull * rho
out = t_round * faces
oms = out / men
print("coal per round = %.3f t, daily output = %.2f t" % (t_round, out))
print("OMS = %.5f t -> %.2f" % (oms, oms))
print("mistakes: /(330*3) -> %.2f; x3 shifts -> %.2f" % (out / (men * 3), out * 3 / men))
