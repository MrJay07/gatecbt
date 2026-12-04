# GATE 2010 MN Q30: fixed top pulley, hanging lower pulley (20 N), 50 N pull
T2 = 50.0          # rope over the lower pulley: one end on W, other end pulled with 50 N
Wp = 20.0          # weight of the lower (hanging) pulley
T1 = 2 * T2 + Wp   # rope 1 holds the lower pulley, passes over the fixed pulley to W
W = T1 + T2
print(f"T2 = {T2} N, T1 = 2*T2 + Wp = {T1} N, W = T1 + T2 = {W} N")
print(f"ignoring pulley weight: {2*T2 + T2} N; subtracting it: {2*T2 - Wp + T2} N")
