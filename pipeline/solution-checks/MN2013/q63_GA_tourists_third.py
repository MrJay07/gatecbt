# GATE 2013 GA Q63: which two countries make up one third of the tourists
t = {"USA": 2000, "England": 3500, "Germany": 1200, "Italy": 1100, "Japan": 2400, "Australia": 2300, "France": 1000}
tot = sum(t.values())
print(f"total = {tot}, one third = {tot/3}")
for a, b in [("USA", "Japan"), ("USA", "Australia"), ("England", "France"), ("Japan", "Australia")]:
    print(f"{a}+{b} = {t[a]+t[b]}")
