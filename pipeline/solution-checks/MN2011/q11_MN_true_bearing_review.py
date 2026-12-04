# Review check, GATE 2011 MN Q.11: true quadrantal bearing; what each option implies.
def dms(d, m=0, s=0): return d + m/60 + s/3600
def fmt(x):
    x = round(x * 3600); d, r = divmod(x, 3600); m, s = divmod(r, 60); return f"{d}d {m:02d}' {s:02d}\""
mag = dms(116, 20, 20); dec = 20.0
true = mag + dec
print("true WCB (magnetic + east declination) =", fmt(true), "-> S", fmt(180 - true), "E")
print("declination subtracted:", fmt(mag - dec), "-> S", fmt(180 - (mag - dec)), "E")
print("given WCB taken as already true -> S", fmt(180 - mag), "E")
opts = {"A": ("SE", dms(41, 59, 40)), "B": ("SE", dms(43, 39, 40)), "C": ("SW", dms(45, 59, 40)), "D": ("SW", dms(47, 59, 40))}
for k, (q, a) in opts.items():
    wcb = 180 - a if q == "SE" else 180 + a
    print(f"option {k}: true WCB {fmt(wcb)}; declination needed from 116d20'20\" = {fmt(wcb - mag)}; magnetic WCB needed with 20d E = {fmt(wcb - dec)}")
