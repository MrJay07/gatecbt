# GATE 2011 MN Q22: availability and utilization from monthly time study
total, maint, work = 400.0, 100.0, 240.0
avail_h = total - maint
print(f"available hours = {total} - {maint} = {avail_h}")
print(f"physical availability = {avail_h}/{total} = {100*avail_h/total:.1f} %")
print(f"utilization (use of availability) = {work}/{avail_h} = {100*work/avail_h:.1f} %")
print(f"effective utilization (work/scheduled) = {work}/{total} = {100*work/total:.1f} %")
print(f"mechanical availability W/(W+R) = {work}/{work+maint} = {100*work/(work+maint):.1f} %")
