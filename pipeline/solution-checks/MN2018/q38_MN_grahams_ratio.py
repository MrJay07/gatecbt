# GATE 2018 MN Q38: Graham's ratio = CO produced / O2 deficiency x 100
co_in, co_out = 10e-4, 80e-4        # % (1 ppm = 1e-4 %)
o2_in, o2_out = 20.78, 20.52
dco = co_out - co_in
do2 = o2_in - o2_out
print("CO produced =", round(dco, 6), "%  O2 deficiency =", round(do2, 4), "%")
print("GR =", round(dco/do2*100, 4), "%")
print("mistake using total 80 ppm:", round(co_out/do2*100, 4))
print("mistake using 20.93 fresh air ref:", round(dco/(20.93-o2_out)*100, 4))
