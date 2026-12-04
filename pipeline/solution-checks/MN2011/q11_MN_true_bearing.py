# GATE 2011 MN Q11: magnetic WCB 116 20' 20", declination 20 deg E -> true QB
def dms(d, m, s): return d + m/60 + s/3600
def to_dms(x):
    d = int(x); m = int(round((x-d)*3600))//60; s = int(round((x-d)*3600)) % 60
    return f"{d} deg {m}' {s}\""
mag = dms(116, 20, 20)
true = mag + 20.0          # east declination: true = magnetic + declination
print("true WCB =", to_dms(true))
print("true QB = S", to_dms(180 - true), "E")
wrong = mag - 20.0
print("mistake (declination subtracted): WCB", to_dms(wrong), "-> QB = S", to_dms(180-wrong), "E")
print("mistake (no correction): QB = S", to_dms(180-mag), "E")
