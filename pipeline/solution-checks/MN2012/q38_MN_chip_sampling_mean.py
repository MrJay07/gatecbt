# GATE 2012 MN Q38: length-and-width weighted mean assay of irregular chip samples
x = [2, 8, 10, 16]; w = [70, 80, 60, 100]; a = [5, 7, 6, 4]
mids = [(x[i] + x[i + 1]) / 2 for i in range(3)]
L = [mids[0] - 0, mids[1] - mids[0], mids[2] - mids[1], 2 * (x[3] - mids[2])]
print("mid-points", mids, "influence lengths", L)
num = sum(l * wi * ai for l, wi, ai in zip(L, w, a)); den = sum(l * wi for l, wi in zip(L, w))
print("sum L*w*a =", num, " sum L*w =", den, " mean =", round(num / den, 4))
L1 = [6, 4, 4, 6]
print("if first sample also extends 3 m behind the start:", round(sum(l*wi*ai for l,wi,ai in zip(L1,w,a))/sum(l*wi for l,wi in zip(L1,w)), 4))
print("arithmetic mean:", sum(a) / 4)
print("width-weighted only:", round(sum(wi * ai for wi, ai in zip(w, a)) / sum(w), 4))
print("length-weighted only:", round(sum(l * ai for l, ai in zip(L, a)) / sum(L), 4))
