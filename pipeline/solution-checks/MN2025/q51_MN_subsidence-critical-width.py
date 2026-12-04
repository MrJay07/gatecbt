# GATE 2025 MN Q51 - critical width / depth from s = Smax/2 [1.002 - tanh(4.8 x/H)]
import math
c = 1.002
# s = Smax when tanh(4.8 x / H) = c - 2 = -0.998
t = c - 2
z = math.atanh(t)               # = 4.8 x / H
xH = z / 4.8
print("tanh argument at s = Smax:", round(z, 5), " x/H =", round(xH, 5))
print("s/Smax at x = 0:", c / 2, "; s/Smax as x -> +inf:", (c - 1) / 2, "; as x -> -inf:", (c + 1) / 2)
W_H = 2 * abs(xH)
print("critical width / depth = 2|x|/H =", round(W_H, 5))
print("equivalent angle of draw (deg) =", round(math.degrees(math.atan(abs(xH))), 3))
print("mistake: only one side |x|/H =", round(abs(xH), 4))
