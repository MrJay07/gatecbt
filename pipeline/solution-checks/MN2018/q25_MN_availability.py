# GATE 2018 MN Q25: availability from shift status bar (8 h shift)
down = [(1, 3), (5, 6), (7.5, 8)]
shift = 8.0
td = sum(b - a for a, b in down)
up = shift - td
print("breakdown h =", td, " up h =", up)
print("availability % =", up / shift * 100)
mtbf = up / 3; mttr = td / 3
print("MTBF =", round(mtbf, 4), "MTTR =", round(mttr, 4), "A =", round(mtbf/(mtbf+mttr)*100, 4))
print("mistake down/shift % =", td/shift*100)
