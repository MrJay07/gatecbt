# GATE 2009 MN Q23: div F for F = 4x^2 i + 3xy^2 j + xyz^3 k at (1,1,2)
x, y, z = 1.0, 1.0, 2.0
dFx = 8 * x
dFy = 6 * x * y
dFz = 3 * x * y * z ** 2
print(f"dFx/dx = {dFx}, dFy/dy = {dFy}, dFz/dz = {dFz}, div F = {dFx + dFy + dFz}")
# numerical check by central differences
F = lambda x, y, z: (4 * x * x, 3 * x * y * y, x * y * z ** 3)
h = 1e-5
num = ((F(x + h, y, z)[0] - F(x - h, y, z)[0]) + (F(x, y + h, z)[1] - F(x, y - h, z)[1])
       + (F(x, y, z + h)[2] - F(x, y, z - h)[2])) / (2 * h)
print(f"numerical div F = {num:.6f}")
