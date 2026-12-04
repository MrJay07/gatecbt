# GATE 2025 MN Q50 - rolling resistance of a locomotive-hauled train on 1 in 20 up-grade
m_loco, n, m_car = 2.5, 5, 3.0   # t
F = 1800.0                        # kN as printed
g, a = 10.0, 0.5
sin_t = 1 / 20
M = m_loco + n * m_car
F_acc = M * a                     # t x m/s2 = kN
F_grade = M * g * sin_t           # kN
R = F - F_acc - F_grade
print("train mass (t) =", M)
print("inertia force (kN) =", F_acc, " grade resistance (kN) =", F_grade)
print("rolling resistance total (kN) =", R, " per tonne =", round(R / M, 4))
print("per tonne of cars only =", round(R / (n * m_car), 4))
print("if F were 18 kN: per tonne =", round((18 - F_acc - F_grade) / M, 4))
print("ignoring inertia:", round((F - F_grade) / M, 4), " ignoring grade:", round((F - F_acc) / M, 4))
