# GATE 2025 MN Q33: OMS of a bord-and-pillar panel
rounds, w, h, pull, sg, men = 8, 4.2, 2.5, 1.2, 1.4, 100
per_round = w * h * pull * sg
output = rounds * per_round
print(f"coal per round = {w}*{h}*{pull}*{sg} = {per_round:.4f} t")
print(f"output per shift = {output:.4f} t, OMS = {output / men:.4f} -> {output / men:.2f} t")
print(f"ignoring SG: {rounds * w * h * pull / men:.4f}")
