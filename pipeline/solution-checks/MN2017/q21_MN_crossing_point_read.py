# Q21 (MN2017): read the crossing points off the figure (pixel calibration of the snapshot)
# axis calibration from the snapshot: t=0 at x=411 px, t=100 at x=866 px; T=0 at y=690 px, T=350 at y=190 px
def t_of(px): return (px - 411) / ((866 - 411) / 100)
def T_of(py): return (690 - py) / ((690 - 190) / 350)
for name, (px, py) in {"coal B": (950, 480), "coal A": (1085, 435)}.items():
    print(f"{name}: crosses furnace line at t ~ {t_of(px):.0f} min, T ~ {T_of(py):.0f} deg C")
# furnace line read as about T = 25 + 1.0 t
for t in (118, 148):
    print(f"furnace at t={t} min: {25 + t:.0f} deg C")
