# GATE 2014 MN Q17: CMR 1957 respirable dust limit, free silica > 5 %: 15 / (% free silica) mg/m3
silica = 7.5
limit = 15 / silica if silica > 5 else 3.0
print("limit =", limit, "mg/m3")
print("mistake: 3 mg/m3 cap used regardless:", 3.0)
for opt in (2.0, 2.2, 2.5, 2.7):
    print("option", opt, "mg/m3 -> would need free silica =", round(15 / opt, 2), "%")
