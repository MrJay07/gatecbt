# GATE 2018 MN Q46: props per shift
pull = 0.9 * 1.5
area_round = 3.6 * pull
area = 6 * area_round
print("pull =", pull, "m ; area per round =", round(area_round, 4), "m2 ; area per shift =", round(area, 4), "m2")
print("props @1.44 per m2 =", round(area*1.44, 4), " ; per round =", round(area_round*1.44, 4))
print("reading 1 prop per 1.44 m2 =", round(area/1.44, 4))
print("mistake full hole length:", round(6*3.6*1.5*1.44, 4))
