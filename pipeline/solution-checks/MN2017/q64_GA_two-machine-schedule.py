# GATE 2017 GA Q64: 10 single jobs on two identical machines, minimise makespan
from itertools import product
jobs = [30, 30, 20, 20, 20, 60, 15, 15, 15, 15]
tot = sum(jobs)
best = min(max(sum(j for j, a in zip(jobs, asg) if a), sum(j for j, a in zip(jobs, asg) if not a))
           for asg in product([0, 1], repeat=len(jobs)))
print(f"total work = {tot} min, lower bound = {tot/2} min, best makespan = {best} min = {best/60} h")
