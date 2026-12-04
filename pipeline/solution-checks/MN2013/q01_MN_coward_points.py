# GATE 2013 MN Q1: oxygen content of methane-air mixtures (points on the air line of Coward's diagram)
O2_air = 20.93
for ch4 in (5.0, 5.8, 14.0, 15.0):
    print(f"{ch4:5.1f}% CH4 in air -> O2 = {O2_air*(1-ch4/100):.2f}%")
print("nose point (option C): 5.8% CH4 at 12.1% O2 -> O2 well below the air line value",
      f"{O2_air*(1-5.8/100):.2f}%, i.e. air diluted by inert gas")
