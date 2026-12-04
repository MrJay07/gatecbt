# GATE 2012 MN Q28: reactions of beam PQ (hinge P, roller R at 6 m), 40 N at 4 m, UDL 10 N/m on last 2 m
F, xF = 40.0, 4.0
w, a, b = 10.0, 6.0, 8.0
W = w * (b - a)
xW = (a + b) / 2
xR = 6.0
R_R = (F * xF + W * xW) / xR
R_P = F + W - R_R
print(f"UDL resultant = {W} N at {xW} m")
print(f"R_R = {R_R:.2f} N, R_P = {R_P:.2f} N")
print(f"check moment about R: {R_P*xR - F*(xR-xF) + W*(xW-xR):.2e}")
print(f"mistake - UDL ignored: R_R = {F*xF/xR:.2f} N")
print(f"mistake - lever arm of R taken as 8 m: R = {(F*xF + W*xW)/8:.2f} N")
