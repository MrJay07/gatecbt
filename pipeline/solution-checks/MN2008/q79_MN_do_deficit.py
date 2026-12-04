# GATE 2008 MN Q79: initial oxygen deficit of the mixture (DO_sat = 9.3 mg/l), using Q78
C = (1.5 * 2 + 7 * 6) / 8.5
print(f"DO mix (Q78) = {C:.3f} mg/l")
print(f"initial deficit D0 = 9.3 - {C:.3f} = {9.3 - C:.3f} mg/l")
print(f"(using the simple average 4.0: {9.3 - 4.0:.1f}; using river DO 6: {9.3-6:.1f})")
for opt, d in (("A", 2.4), ("C", 6.8), ("D", 14.6)):
    print(f"option {opt} {d} implies mixture DO = {9.3 - d:.1f} mg/l")
