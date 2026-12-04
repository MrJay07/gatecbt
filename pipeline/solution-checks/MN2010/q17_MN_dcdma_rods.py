# GATE 2010 MN Q17: DCDMA W-series drill rod outside diameters, inch -> mm
rods = {"EW": 1.375, "AW": 1.75, "BW": 2.125, "NW": 2.625}
for k, v in rods.items():
    print(f"{k}: {v} in = {v*25.4:.2f} mm")
