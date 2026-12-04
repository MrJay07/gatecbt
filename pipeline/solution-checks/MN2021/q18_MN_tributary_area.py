# GATE 2021 MN Q18: tributary area theory sigma_p = sigma_v / (1 - R)
sv = 1.0
prev = None
for R in [0.0, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]:
    sp = sv / (1 - R)
    slope = sv / (1 - R)**2
    print(f"R = {R:.2f}: sigma_p/sigma_v = {sp:6.3f}, slope d(sigma_p)/dR = {slope:7.2f}")
print("slope rises with R (second derivative 2*sv/(1-R)^3 > 0): curve is convex, rising slowly then steeply -> curve C")
