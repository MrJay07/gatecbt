# GATE 2016 MN Q24 - CPM slack of activity b
# nodes: 1 start, 2 top, 3 bottom, 4 end; a:1-2(4) b:1-3(3) c:2-3(5) d:2-4(4) e:3-4(7)
acts = {"a": (1, 2, 4), "b": (1, 3, 3), "c": (2, 3, 5), "d": (2, 4, 4), "e": (3, 4, 7)}
E = {1: 0}
for n in (2, 3, 4):
    E[n] = max(E[i] + t for (i, j, t) in acts.values() if j == n)
L = {4: E[4]}
for n in (3, 2, 1):
    L[n] = min(L[j] - t for (i, j, t) in acts.values() if i == n)
print("earliest event times:", E)
print("latest event times:", L)
for k, (i, j, t) in acts.items():
    print(k, "total float =", L[j] - E[i] - t)
print("paths: a-d =", 4 + 4, " a-c-e =", 4 + 5 + 7, " b-e =", 3 + 7)
