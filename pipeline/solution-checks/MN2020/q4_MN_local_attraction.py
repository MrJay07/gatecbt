# GATE 2020 MN Q4: FB - BB difference for each line (180 deg means both end stations free)
lines = {"PQ": ((132, 30), (313, 30)), "QR": ((123, 30), (303, 30)),
         "RS": ((182, 30), (2, 15)), "ST": ((288, 45), (108, 0))}
for k, (fb, bb) in lines.items():
    f = fb[0] + fb[1] / 60
    b = bb[0] + bb[1] / 60
    d = abs(f - b)
    dm = round(d * 60)
    print(f"{k}: FB={f:.4f}, BB={b:.4f}, |FB-BB| = {dm//60} deg {dm%60} min, error from 180 = {d-180:+.4f} deg")
