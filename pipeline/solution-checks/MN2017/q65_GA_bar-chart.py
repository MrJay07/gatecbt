# GATE 2017 GA Q65: values read from the stacked bar chart (chair, table, bed)
data = {"C1": (2, 7, 3), "C2": (10, 2, 8), "C3": (5, 8, 2), "C4": (2, 3, 3), "C5": (4, 10, 1)}
for k, (c, t, b) in data.items(): print(f"{k}: chair {c}, table {t}, bed {b}, total {c+t+b}")
print("i: beds C2 =", data["C2"][2], ", tables C3 =", data["C3"][1])
chairs = sum(v[0] for v in data.values()); tables = sum(v[1] for v in data.values())
print(f"ii: chairs = {chairs}, tables = {tables}, chairs < tables: {chairs < tables}")
