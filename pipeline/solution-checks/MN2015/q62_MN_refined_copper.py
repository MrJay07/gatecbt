# GATE 2015 MN Q62: refined copper per tonne of ore
ore = 1000.0                 # kg
cu_ore = ore * 0.0065
cu_conc = cu_ore * 0.85
conc = cu_conc / 0.20
smelt_loss = 5.0 * conc / 1000
blister = cu_conc - smelt_loss
refine_loss = 2.0 * blister / 1000
refined = blister - refine_loss
print("Cu in ore, kg =", cu_ore)
print("Cu in concentrate, kg =", round(cu_conc, 5), " concentrate mass, kg =", round(conc, 5))
print("smelting loss, kg =", round(smelt_loss, 6), " blister Cu, kg =", round(blister, 6))
print("refining loss, kg =", round(refine_loss, 6), " refined Cu, kg =", round(refined, 5))
print("mistake - no losses after milling:", cu_conc)
print("mistake - concentrate taken as 85 kg/t ore:", round(cu_conc - 5 * 0.085, 4), "->", round((cu_conc - 5 * 0.085) * (1 - 0.002), 4))
print("mistake - concentrate from 6.5 kg Cu (no recovery):", round((cu_conc - 5 * (cu_ore / 0.2) / 1000) * 0.998, 4))
