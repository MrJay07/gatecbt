# GATE 2009 MN Q47: operating cash inflow
rev, cost, dep = 900, 300, 100
pbt = rev - cost - dep
tax = 0.5 * pbt
pat = pbt - tax
print("PBT =", pbt, " tax =", tax, " PAT =", pat)
print("operating cash inflow = PAT + depreciation =", pat + dep)
print("check: revenue - cost - tax =", rev - cost - tax)
