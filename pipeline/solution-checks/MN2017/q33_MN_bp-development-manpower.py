# GATE 2017 MN Q33: manpower per shift in B&P development from OMS
w, h, pull, rho = 4.8, 2.4, 1.2, 1.4      # m, m, m, t/m3
faces_per_shift, shifts = 6, 3
OMS = 2.5                                 # t per man-shift
per_face = w * h * pull * rho
per_shift = per_face * faces_per_shift
per_day = per_shift * shifts
manshifts_day = per_day / OMS
print(f"coal per face blast = {per_face:.4f} t")
print(f"coal per shift = {per_shift:.4f} t, per day = {per_day:.4f} t")
print(f"man-shifts per day = {manshifts_day:.4f}, manpower per shift = {manshifts_day/shifts:.4f}")
print(f"mistake: daily output / OMS taken as per-shift manpower = {per_day/OMS:.2f}")
print(f"mistake: volume without density, per shift / OMS = {w*h*pull*faces_per_shift/OMS:.2f}")
