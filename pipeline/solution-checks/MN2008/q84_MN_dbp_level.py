# GATE 2008 MN Q84: draw-bar pull of a loco on level track
m, mu, rr, g = 10000.0, 0.25, 0.10, 9.81
W = m * g
TE = mu * W
R = rr * W
print(f"W = {W:.0f} N; adhesive tractive effort = {TE:.0f} N; running resistance = {R:.0f} N")
print(f"DBP = {(TE - R)/1000:.3f} kN")
print(f"(adhesive effort alone: {TE/1000:.2f} kN)")
