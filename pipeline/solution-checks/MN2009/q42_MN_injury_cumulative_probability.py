# GATE 2009 MN Q42: cumulative probability of roof falls + falls of person
d = {"roof": 27, "person": 22, "haulage": 17, "explosives": 5, "other": 4}
N = sum(d.values())
print("total injuries =", N)
print("P(roof) = %.4f, P(person) = %.4f" % (d["roof"] / N, d["person"] / N))
print("cumulative = %d/%d = %.4f" % (d["roof"] + d["person"], N, (d["roof"] + d["person"]) / N))
print("27/75 = %.2f, 22/75 = %.2f" % (27 / N, 22 / N))
