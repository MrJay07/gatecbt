# GATE 2015 MN Q33: total injury rate per 1000 persons employed
persons = 1200
fatal, serious, reportable = 2, 6, 8
total = fatal + serious + reportable
print("total injuries =", total)
print("total injury rate per 1000 persons =", round(total / persons * 1000, 4))
print("mistake - non-fatal only (serious + reportable):", round((serious + reportable) / persons * 1000, 4))
print("mistake - serious + fatal only:", round((serious + fatal) / persons * 1000, 4))
