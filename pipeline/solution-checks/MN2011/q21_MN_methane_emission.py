# GATE 2011 MN Q21: specific methane emission of a longwall face
Q, ci, cr, prod = 15.0, 0.001, 0.008, 2000.0
q_ch4 = Q*(cr-ci)                # m3/s of methane added on the face
per_day = q_ch4*86400
print(f"methane = {Q} x ({cr}-{ci}) = {q_ch4:.4f} m3/s = {per_day:.0f} m3/day")
print(f"specific emission = {per_day:.0f}/{prod:.0f} = {per_day/prod:.3f} m3/t")
print(f"mistake: return concentration only -> {Q*cr*86400/prod:.2f} m3/t ; sum of both -> {Q*(cr+ci)*86400/prod:.2f} m3/t")
