# GATE 2022 MN Q22: hydraulic radius of a 200 m x 40 m undercut and Laubscher's stability chart
L, W = 200.0, 40.0
HR = L * W / (2 * (L + W))
print("area =", L * W, "m2, perimeter =", 2 * (L + W), "m, HR =", round(HR, 3), "m")
# chart read from the snapshot: frame x=444 px at HR 0, 9.48 px per m; y=605 px at MRMR 0, 4.8 px per unit
px_per_m, x0 = 9.48, 444
y50 = 605 - 50 * 4.8
upper_px, lower_px = 559, 687.5   # dark-pixel columns of the two curves on the MRMR = 50 row
print("MRMR 50 row at y =", y50, "px")
print("stable/supportable boundary at MRMR 50: HR =", round((upper_px - x0) / px_per_m, 1), "m")
print("supportable/caving boundary at MRMR 50: HR =", round((lower_px - x0) / px_per_m, 1), "m")
