# GATE 2019 MN Q26: stone thrown up from A; v at +h, 2v at -h; find max height above A
# u^2 - 2gh = v^2 ; u^2 + 2gh = 4v^2  -> 4gh = 3v^2
g, h = 9.81, 1.0   # any values; result scales with h
v2 = 4 * g * h / 3
u2 = v2 + 2 * g * h
H = u2 / (2 * g)
print(f"v^2 = 4gh/3 = {v2:.5f}, u^2 = {u2:.5f} (= 10gh/3 = {10*g*h/3:.5f})")
print(f"H = u^2/2g = {H:.5f} h ; 5/3 = {5/3:.5f}")
# check the downward condition: speed at -h equals sqrt(u^2 + 2gh)
print(f"speed at -h = {(u2 + 2*g*h)**0.5:.5f}, 2v = {2*v2**0.5:.5f}")
# test each option: H -> u^2 = 2gH ; v^2 at +h = u^2 - 2gh ; speed^2 at -h = u^2 + 2gh ; need ratio of speeds = 2
for lab, Hh in (("A", 5/3), ("B", 4/3), ("C", 6/7), ("D", 2.0)):
    u2 = 2 * g * Hh * h
    up = u2 - 2 * g * h
    down = u2 + 2 * g * h
    if up <= 0:
        print(f"({lab}) H = {Hh:.4f}h < h: stone never reaches height h")
    else:
        print(f"({lab}) H = {Hh:.4f}h: speed ratio (below/above) = {(down/up)**0.5:.4f}")
