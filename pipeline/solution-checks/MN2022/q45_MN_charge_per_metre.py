# GATE 2022 MN Q45 - linear charge concentration from powder factor and hole geometry
V, N, D, H, PF = 320000.0, 100, 0.200, 30.0, 3.2
per_hole_vol = V / N
Q = per_hole_vol / PF
sub, stem = 8 * D, 25 * D
L_hole = H + sub
L_charge = L_hole - stem
q = Q / L_charge
print("rock per hole = %.1f m3, explosive per hole = %.2f kg" % (per_hole_vol, Q))
print("hole length = %.2f m, stemming = %.2f m, charge length = %.2f m" % (L_hole, stem, L_charge))
print("charge per metre = %.4f kg/m -> %.2f" % (q, q))
print("mistakes: no subgrade -> %.2f; whole hole length -> %.2f; bench height as charge length -> %.2f"
      % (Q / (H - stem), Q / L_hole, Q / H))
