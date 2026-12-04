# GATE 2010 MN Q43: network A->B (4), B->C parallel (10, 6, 2), C->D (2); crash cost Rs 1000/day
# Middle B-C activity read as 6, as the published solution uses (glyph check: q43_MN_label_glyph_review.py); 8 is printed as the alternative.
AB, CD, rate = 4, 2, 1000
for bc in ([10, 8, 2], [10, 6, 2]):
    paths = [AB + d + CD for d in bc]
    print("B-C durations", bc, "-> path lengths", paths, "; normal duration", max(paths))
    floor = min(bc)                      # B-C cannot be shorter than the shortest parallel activity
    crash_days = sum(d - floor for d in bc)
    print("  crash each B-C activity down to", floor, "d: crash-days =", crash_days,
          "; project =", AB + floor + CD, "d; cost = Rs", crash_days * rate)
