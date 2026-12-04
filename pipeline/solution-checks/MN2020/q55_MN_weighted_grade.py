# GATE 2020 MN Q55: average grade by triangular areas of influence, weighted by area x thickness
blocks = {  # name: (area m2, grade %, thickness m)
    "ABD (upper-left)": (0.5*200*200, 30, 10),
    "B-C-centre (right)": (0.5*200*100, 35, 12),
    "D-centre-midDC": (0.5*100*100, 25, 8),
    "midDC-centre-C": (0.5*100*100, 32, 8),
}
tot_A = sum(a for a, g, t in blocks.values())
V = sum(a*t for a, g, t in blocks.values())
GV = sum(a*t*g for a, g, t in blocks.values())
for k, (a, g, t) in blocks.items():
    print(f"{k}: area {a:.0f}, volume {a*t:.0f}, grade x vol {a*t*g:.0f}")
print("total area =", tot_A, "(square 200 x 200 =", 200*200, ")")
print("average grade =", GV/V, f"-> {GV/V:.1f}")
print("mistake, area only:", f"{sum(a*g for a, g, t in blocks.values())/tot_A:.1f}",
      "; thickness only:", f"{sum(g*t for a, g, t in blocks.values())/sum(t for a, g, t in blocks.values()):.1f}",
      "; plain mean:", f"{sum(g for a, g, t in blocks.values())/4:.1f}")
