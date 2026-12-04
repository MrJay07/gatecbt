# GATE 2022 MN Q13: square wave f = -k on (-pi,0), k on (0,pi); constant Fourier term
import math
k = 3.0
N = 200000
dx = 2 * math.pi / N
xs = [-math.pi + (i + 0.5) * dx for i in range(N)]
f = lambda x: -k if x < 0 else k
a0 = sum(f(x) for x in xs) * dx / math.pi          # a0 = (1/pi) int f dx
b1 = sum(f(x) * math.sin(x) for x in xs) * dx / math.pi
print("a0 =", round(a0, 9), " a0/2 =", round(a0 / 2, 9))
print("b1 =", round(b1, 6), " expected 4k/pi =", round(4 * k / math.pi, 6))
