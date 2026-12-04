# GATE 2011 MN Q48 - copper reporting to concentrate
feed, grade, rec = 1000.0, 0.015, 0.90
cu_feed = feed * grade
print("Cu in feed =", cu_feed, "kg;  Cu in concentrate =", round(cu_feed * rec, 4), "kg")
for o in (13.5, 14.0, 14.5, 15.0):
    print(f"option {o} kg -> implied recovery {100*o/cu_feed:.2f} %")
