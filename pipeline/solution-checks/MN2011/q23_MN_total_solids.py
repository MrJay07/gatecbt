# GATE 2011 MN Q23: total (dry) solids in waste water
dish, dish_solids, vol_ml = 48.6232, 48.6432, 100.0
mg = (dish_solids - dish)*1000
print(f"solids = {mg:.1f} mg in {vol_ml} ml -> {mg*1000/vol_ml:.0f} mg/l")
print(f"mistake: forgetting to scale 100 ml to 1 l -> {mg:.0f} mg/l")
