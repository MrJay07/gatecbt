# GATE 2022 MN GA Q9: brute force over who copied and who tells the truth
people = "PQRST"
for culprit in people:
    for mask in range(32):
        truth = {p: bool(mask >> i & 1) for i, p in enumerate(people)}
        stmt = {
            "P": culprit == "R",
            "Q": culprit == "S",
            "R": culprit != "P",
            "S": sum(truth.values()) == 1,
            "T": truth["R"],
        }
        consistent = all(truth[p] == stmt[p] for p in people) and truth["S"]
        if consistent:
            print("culprit:", culprit, " truth-tellers:", [p for p in people if truth[p]])
