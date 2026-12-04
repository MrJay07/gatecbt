# GATE 2017 GA Q62: allocate rooms in order of seniority
students = [("Amar", "P", ["R", "S", "Q"]), ("Akbar", None, ["R", "S"]),
            ("Anthony", "Q", ["P"]), ("Ajit", "S", ["Q", "P", "R"])]
rooms = {"P", "Q", "R", "S"}
final, taken = {}, set()
for name, cur, prefs in students:          # most senior first
    got = next((r for r in prefs if r not in taken), None)
    if got is None and cur is not None and cur not in taken:
        got = cur                          # keeps current room if nothing better is free
    final[name] = got
    if got: taken.add(got)
    print(f"{name}: allotted {got}")
