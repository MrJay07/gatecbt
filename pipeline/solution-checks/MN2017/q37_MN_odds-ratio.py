# GATE 2017 MN Q37: odds ratio of injury, younger vs older group
a, b = 20, 130   # younger: injured, non-injured
c, d = 30, 320   # older: injured, non-injured
odds_y = a / b; odds_o = c / d
OR = odds_y / odds_o
print(f"odds younger = {odds_y:.5f}, odds older = {odds_o:.5f}")
print(f"odds ratio = {OR:.4f} -> {OR:.2f}")
RR = (a/(a+b)) / (c/(c+d))
print(f"mistake: relative risk = {RR:.4f}")
print(f"mistake: inverted ratio = {1/OR:.4f}")
