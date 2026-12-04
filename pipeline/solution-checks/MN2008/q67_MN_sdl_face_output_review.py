# GATE 2008 MN Q67 (review): which face gives the most SDL output in 5 h, under each reading of the clearance times.
import math

faces = [("Development", 16, 1.25), ("Splitting", 17, 1.20), ("Slicing", 18, 1.30), ("Heightening", 20, 1.50)]
T = 5.0


def hmm_to_h(x):
    """read 1.25 as 1 h 25 min"""
    h = int(x)
    return h + round((x - h) * 100) / 60


for label, conv in (("decimal hours", lambda x: x), ("hours.minutes", hmm_to_h)):
    print("== times read as %s" % label)
    rows = []
    for name, t_blast, x in faces:
        t = conv(x)
        rate = t_blast / t
        whole = math.floor(T / t + 1e-9)
        rows.append((name, t * 60, rate, rate * T, whole, whole * t_blast))
        print("  %-11s clearance %5.1f min  %.2f t/h -> %5.1f t in 5 h; %d whole rounds -> %d t"
              % (name, t * 60, rate, rate * T, whole, whole * t_blast))
    print("  best by rate: %s; best by whole rounds: %s"
          % (max(rows, key=lambda r: r[3])[0], max(rows, key=lambda r: r[5])[0]))
