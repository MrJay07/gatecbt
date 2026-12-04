# GATE 2017 MN Q53: Poisson, 60 errors in 600 pages, P(no error in 4 pages)
import math
lam_page = 60/600
lam4 = 4*lam_page
P = math.exp(-lam4)
print(f"lambda per page = {lam_page}, for 4 pages = {lam4}")
print(f"P(0) = e^-{lam4} = {P:.6f} -> {P:.4f}")
print(f"mistake: one page only = {math.exp(-lam_page):.4f}; mistake: binomial (1-0.1)^4 = {0.9**4:.4f}")
