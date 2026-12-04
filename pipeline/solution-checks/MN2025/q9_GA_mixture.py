# GATE 2025 GA Q9: P costs 800/5 per kg, Q costs 800/4 per kg; mix sold at 192/kg with 8% profit
cp_P, cp_Q = 800 / 5, 800 / 4
cp_mix = 192 / 1.08
print(f"cost P = {cp_P}, cost Q = {cp_Q}, mix cost = {cp_mix:.4f}")
r = (cp_Q - cp_mix) / (cp_mix - cp_P)
print(f"P:Q = {cp_Q - cp_mix:.4f} : {cp_mix - cp_P:.4f} = {r:.4f} (5/4 = {5/4})")
for k, (a, b) in {'A': (5, 4), 'B': (3, 4), 'C': (3, 2), 'D': (1, 1)}.items():
    c = (a * cp_P + b * cp_Q) / (a + b)
    print(k, f"{a}:{b} cost {c:.2f}/kg profit {100 * (192 - c) / c:.2f}%")
