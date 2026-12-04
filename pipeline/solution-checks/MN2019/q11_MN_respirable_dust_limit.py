# GATE 2019 MN Q11: respirable dust limit (8-h average) in coal mines
# 3 mg/m3 if free silica <= 5 %, otherwise 15/(% respirable free silica) mg/m3
silica = 4.5
limit = 3.0 if silica <= 5 else 15 / silica
print(f"free silica = {silica} % -> limit = {limit} mg/m3")
print(f"wrongly applying 15/%silica: {15/silica:.2f} mg/m3")
