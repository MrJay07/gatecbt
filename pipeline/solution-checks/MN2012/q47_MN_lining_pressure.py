# GATE 2012 MN Q47: rock-lining interface pressure (data incomplete; see solution)
p0, G, E, a = 20.0, 2000.0, 3000.0, 1.85   # MPa, MPa, MPa, m
# rock wall: u = (p0 - p) a / (2G); lining: u = p a / E (solid core, nu neglected)
p_consistent = p0 * E / (E + 2 * G)
print("dimensionally consistent solid-core estimate p = p0 E/(E+2G) =", round(p_consistent, 3), "MPa")
# setters' apparent relation: (p0 - p) a / (2G) = p / E
for k in (1, 2 ** 0.5, 2):
    p = p0 / (1 + k * 2 * G / (E * a))
    print("p0/(1 + k*2G/(E a)), k = %.4f -> %.3f MPa" % (k, p))
print("two-thirds of p0 =", round(2 * p0 / 3, 3))
for opt in (8.19, 9.91, 11.62, 13.33):
    print("option", opt, "-> implied lining compliance factor c =", round((p0 - opt) * E / (2 * G * opt), 4), "; c*a =", round((p0 - opt) * E / (2 * G * opt) * a, 4))
