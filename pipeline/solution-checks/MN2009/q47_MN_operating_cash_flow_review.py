"""MN2009 Q47 review: operating cash inflow, and what the key's 250 corresponds to."""
rev, cost, dep = 900, 300, 100
pbt = rev - cost - dep
tax = 0.5 * pbt
pat = pbt - tax
print(f"PBT = {pbt} (table: 500), tax = {tax}, PAT = {pat}")
print(f"operating cash inflow = PAT + depreciation = {pat + dep}")
print(f"direct: revenue - cash cost - tax = {rev - cost - tax}")
print(f"tax-shield form: (rev - cost)(1 - t) + t*dep = {(rev - cost) * 0.5 + 0.5 * dep}")
print(f"key 250 = PAT alone (depreciation not added back) = {pat}")
print(f"depreciation not tax-deductible: 900 - 300 - 0.5*600 = {900 - 300 - 0.5 * 600}")
