# GATE 2020 MN Q41: tailings mass from feed, grade, concentrate grade and recovery
F, f, c, Rec = 2500.0, 0.012, 0.25, 0.93
Cu_feed = F*f
Cu_conc = Rec*Cu_feed
C = Cu_conc/c
T = F - C
t_grade = (Cu_feed - Cu_conc)/T
print("Cu in feed =", Cu_feed, "t; Cu in concentrate =", round(Cu_conc, 4), "t")
print("concentrate =", round(C, 4), "t; tailings =", round(T, 4), "t ->", f"{T:.1f}")
print("tailings grade =", round(100*t_grade, 4), "% Cu")
print("mistake, no recovery:", f"{F - Cu_feed/c:.1f}", "; tailings = (1-R) of feed:", f"{F*(1-Rec):.1f}")
