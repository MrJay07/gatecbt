# GATE 2009 MN Q11: grade of the ore left after rejecting fines (metal balance)
g_all = 63.0   # % Fe, whole deposit
f = 0.30       # mass fraction of fines rejected
g_f = 72.0     # % Fe in the fines
fe_total = 1.0 * g_all          # Fe units per 100 t
fe_fines = f * g_f
fe_rest = fe_total - fe_fines
g_rest = fe_rest / (1 - f)
print(f"Fe in 100 t = {fe_total:.1f} t, in fines = {fe_fines:.1f} t, left = {fe_rest:.1f} t in {100*(1-f):.0f} t")
print(f"effective grade = {g_rest:.2f} % Fe")
print(f"mistake (not dividing by 0.7): {fe_rest:.1f}")
# check every option by blending the fines back in: should give 63 % Fe
for g in (59.1, 53.1, 50.4, 41.4):
    print(f"option {g}: 0.7*{g} + 0.3*72 = {0.7*g + 0.3*72:.2f} % Fe")
