# GATE 2014 MN Q21: caved roof of height H bulks (factor k) to fill H + t
t, k = 3.0, 1.2
H = t / (k - 1)
print("H = t/(k-1) =", round(H, 4), "m")
print("check: bulked volume k*H =", round(k * H, 4), " = H + t =", round(H + t, 4))
print("mistake: H measured from seam floor, H + t =", round(H + t, 4))
print("mistake: H = t/k =", round(t / k, 4), "; H = k*t =", round(k * t, 4))
print("mistake: bulking factor read as 20 % swell of t only, t*k/(k-1) =", round(t * k / (k - 1), 4))
