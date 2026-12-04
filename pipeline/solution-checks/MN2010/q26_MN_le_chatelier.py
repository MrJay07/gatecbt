# GATE 2010 MN Q26: Le Chatelier lower flammability limit of 70% CH4 + 30% CO
p = {"CH4": (70, 5.0), "CO": (30, 13.0)}
s = sum(pi / Li for pi, Li in p.values())
for k, (pi, Li) in p.items():
    print(f"{k}: {pi}/{Li} = {pi/Li:.4f}")
print(f"sum = {s:.4f}; LFL = 100/sum = {100/s:.3f} %")
print(f"weighted average 0.7*5+0.3*13 = {0.7*5+0.3*13:.2f} %")
