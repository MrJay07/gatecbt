# GATE 2025 MN Q60 - NPV with 30 % tax, straight-line depreciation, 10 % discount
cap = 300.0
rev = [200.0, 300.0, 400.0]
opc = [30.0, 40.0, 35.0]
tax, i = 0.30, 0.10
dep = cap / 3
npv = -cap
for y, (R, C) in enumerate(zip(rev, opc), 1):
    ti = R - C - dep
    tx = tax * ti
    cf = R - C - tx
    pv = cf / (1 + i)**y
    npv += pv
    print("year %d: taxable %.2f tax %.2f cash flow %.2f PV %.4f" % (y, ti, tx, cf, pv))
print("NPV (crore) =", round(npv, 4))
# mistakes
n2 = -cap + sum((R - C) * (1 - tax) / (1 + i)**y for y, (R, C) in enumerate(zip(rev, opc), 1))
print("mistake: no depreciation tax shield:", round(n2, 4))
n3 = -cap + sum((R - C - dep) * (1 - tax) / (1 + i)**y for y, (R, C) in enumerate(zip(rev, opc), 1))
print("mistake: profit after tax without adding back depreciation:", round(n3, 4))
n4 = -cap + sum((R - C) / (1 + i)**y for y, (R, C) in enumerate(zip(rev, opc), 1))
print("mistake: no tax:", round(n4, 4))
