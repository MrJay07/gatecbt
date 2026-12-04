# GATE 2021 MN Q50 - CPM, find duration X of H for 30-day completion
dur = {"A": 3, "B": 4, "C": 5, "D": 6, "E": 7, "F": 8, "G": 9}
pred = {"A": [], "B": [], "C": ["A", "B"], "D": ["B"], "E": ["D"], "F": ["C", "E"], "G": ["D"], "H": ["F", "G"]}
EF = {}
for a in ["A", "B", "C", "D", "E", "F", "G"]:
    ES = max([EF[p] for p in pred[a]], default=0)
    EF[a] = ES + dur[a]
    print("%s: ES %d EF %d" % (a, ES, EF[a]))
ES_H = max(EF[p] for p in pred["H"])
print("ES of H = %d, X = 30 - %d = %d" % (ES_H, ES_H, 30 - ES_H))
