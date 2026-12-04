# GATE 2016 GA Q10: y = ln(|e^{|sin(|x|)|}|) for |x| < 2 pi  ->  y = |sin x|
import math
f = lambda x: math.log(abs(math.exp(abs(math.sin(abs(x))))))
for k in (-1.5, -1, -0.5, 0, 0.5, 1, 1.5):
    x = k * math.pi
    print(f"x = {k:+.1f} pi: y = {f(x):.4f}, |sin x| = {abs(math.sin(x)):.4f}, |cos x| = {abs(math.cos(x)):.4f}, sin x = {math.sin(x):+.4f}")
print("min y over grid:", min(f(-2*math.pi + i*4*math.pi/4000) for i in range(1, 4000)))
