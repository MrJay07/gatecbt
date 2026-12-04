# GATE 2021 GA Q9: square side r, quarter circles centred at S and Q; shaded lens area / square area
import math, random
r = 1.0
segment = math.pi * r**2 / 4 - r**2 / 2      # quarter circle minus right triangle
lens = 2 * segment
p = lens / r**2
print(f"quarter circle = {math.pi/4:.6f}, triangle = 0.5, segment = {segment:.6f}")
print(f"lens = {lens:.6f}, P = {p:.6f}, pi/2 - 1 = {math.pi/2 - 1:.6f}")
# Monte Carlo check: S=(0,0), Q=(1,1)
random.seed(1)
N = 400000
hit = 0
for _ in range(N):
    x, y = random.random(), random.random()
    if x*x + y*y <= 1 and (x-1)**2 + (y-1)**2 <= 1:
        hit += 1
print(f"Monte Carlo estimate = {hit/N:.4f}")
print(f"other options: 4 - pi/2 = {4-math.pi/2:.4f}, 1/2, pi/4 = {math.pi/4:.4f}")
