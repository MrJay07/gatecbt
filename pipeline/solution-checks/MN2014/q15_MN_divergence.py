# GATE 2014 MN Q15: div of v = (x+y)(-y i + x j); numerical check by central differences
def vx(x, y): return (x + y) * (-y)
def vy(x, y): return (x + y) * x
h = 1e-5
for (x, y) in [(1.0, 2.0), (3.0, -1.5), (-2.0, 0.7)]:
    div = (vx(x + h, y) - vx(x - h, y)) / (2 * h) + (vy(x, y + h) - vy(x, y - h)) / (2 * h)
    print("(x,y)=(%g,%g): numeric div = %.6f ; x - y = %.6f ; y - x = %.6f ; x^2 - y^2 = %.6f"
          % (x, y, div, x - y, y - x, x * x - y * y))
