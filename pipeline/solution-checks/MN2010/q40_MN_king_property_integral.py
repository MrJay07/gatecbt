# GATE 2010 MN Q40: integral of sin x/(sin x + cos x) from pi/5 to 3pi/10
import math
a, b = math.pi / 5, 3 * math.pi / 10
print("a + b =", a + b, " pi/2 =", math.pi / 2)
f = lambda x: math.sin(x) / (math.sin(x) + math.cos(x))
N = 2000
h = (b - a) / N
s = f(a) + f(b) + sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, N))
I = s * h / 3
print("Simpson value =", round(I, 6))
print("antiderivative x/2 - ln(sin x + cos x)/2:", round((b - a) / 2 - 0.5 * math.log((math.sin(b) + math.cos(b)) / (math.sin(a) + math.cos(a))), 6))
print("pi/20 =", round(math.pi / 20, 6))
print("options: A sin(pi/8)/10 =", round(math.sin(math.pi / 8) / 10, 6), " B pi/10 =", round(math.pi / 10, 6),
      " C sin(pi/5)/10 =", round(math.sin(math.pi / 5) / 10, 6), " D 3pi/10 =", round(3 * math.pi / 10, 6))
print("2I = b - a =", round(b - a, 6))
