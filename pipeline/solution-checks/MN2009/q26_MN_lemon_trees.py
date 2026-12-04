# GATE 2009 MN Q26: maximise (50 + x)(800 - 10x)
best = max(range(0, 81), key=lambda x: (50 + x) * (800 - 10 * x))
print("x* (integer search) =", best)
print("x* from dL/dx = 300 - 20x = 0:", 300 / 20)
for x in (0, 10, 15, 16, 26):
    print(f"x={x}: trees={50+x}, per tree={800-10*x}, total={(50+x)*(800-10*x)}")
