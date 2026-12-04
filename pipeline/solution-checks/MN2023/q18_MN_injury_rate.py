# GATE 2023 MN Q18: total injury rate per 1000 persons employed
serious, reportable, minor = 5, 15, 25
employed = 1200
total = serious + reportable + minor
rate = total / employed * 1000
print(f"total injuries = {total}")
print(f"injury rate per 1000 employed = {total}/{employed} x 1000 = {rate:.2f}")
print(f"minor only = {minor / employed * 1000:.2f}; total x 1.2 = {total * 1.2:.2f}; serious+reportable = {(serious + reportable) / employed * 1000:.2f}")
