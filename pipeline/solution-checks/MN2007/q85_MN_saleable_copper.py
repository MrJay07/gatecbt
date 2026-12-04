# GATE 2007 MN Q85: saleable copper per tonne of ore (linked to Q84)
for grade in (0.58, 0.576, 0.5867):
    cu = grade / 100 * 1000            # kg Cu per t ore
    conc = cu * 0.85                   # after mill recovery
    sale = conc - 1.0                  # minus smelting and refining loss
    print("grade %.4f %%: contained %.3f kg/t, recovered %.3f kg/t, saleable %.3f kg/t" % (grade, cu, conc, sale))
print("forgetting the 1 kg loss: %.3f" % (5.8 * 0.85))
print("loss applied before recovery: %.3f" % ((5.8 - 1.0) * 0.85))
