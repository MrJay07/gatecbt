# GATE 2014 MN Q7: relative bulk strength of emulsion w.r.t. ANFO
ws_anfo, sg_anfo = 912.0, 0.8
ws_em, sg_em = 850.0, 1.2
bs_anfo = ws_anfo * sg_anfo   # kcal per litre (energy per unit volume)
bs_em = ws_em * sg_em
print("ANFO bulk strength =", bs_anfo, "kcal/L")
print("emulsion bulk strength =", bs_em, "kcal/L")
rbs = bs_em / bs_anfo * 100
print("RBS =", round(rbs, 4), "%")
print("mistake: weight strength ratio =", round(ws_em / ws_anfo * 100, 4), "%")
print("mistake: ANFO relative to emulsion =", round(bs_anfo / bs_em * 100, 4), "%")
print("mistake: RWS x SG of emulsion only =", round(ws_em / ws_anfo * sg_em * 100, 4), "%")
