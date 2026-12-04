# GATE 2024 GA Q8: risk values read from the plot at 5000-step intervals
risk = {0: 1.00, 5000: 0.44, 10000: 0.18, 15000: 0.09, 20000: 0.04}
pts = sorted(risk)
for a, b in zip(pts, pts[1:]):
    print(f"{a:>5} -> {b:>5}: reduction = {risk[a] - risk[b]:.2f}")
print("0->10000:", round(risk[0] - risk[10000], 2), " 10000->20000:", round(risk[10000] - risk[20000], 2))
