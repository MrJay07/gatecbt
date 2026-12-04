# GATE 2015 MN Q51: net present value at 10 %
i = 0.10
flows = [1.5, 2.0, 2.0, 1.5]
pv = [cf / (1 + i) ** (t + 1) for t, cf in enumerate(flows)]
for t, v in enumerate(pv, 1):
    print(f"year {t}: PV = {v:.5f}")
print("sum PV =", round(sum(pv), 5))
print("NPV, Rs crore =", round(sum(pv) - 5.0, 5))
print("mistake - undiscounted:", sum(flows) - 5.0)
print("mistake - discounting from year 0:", round(sum(cf / (1 + i) ** t for t, cf in enumerate(flows)) - 5.0, 5))
