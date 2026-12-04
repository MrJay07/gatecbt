# GATE 2017 MN Q50: complete-mix mass balance for a conservative substance
Qu, Cu = 15.0, 30.0
Qt, Ct = 7.0, 50.0
Cd = (Qu*Cu + Qt*Ct) / (Qu + Qt)
print(f"downstream chloride = {Cd:.4f} mg/L -> {Cd:.2f}")
print(f"mistake: simple average = {(Cu+Ct)/2:.2f}; mistake: divide by 15 only = {(Qu*Cu+Qt*Ct)/Qu:.2f}")
