# GATE 2020 MN Q33: strain energy in an axially loaded bar (sample numbers to compare the options)
P, L, A, E = 10e3, 1.0, 1e-3, 200e9
d = P*L/(A*E)
U_grad = 0.5*P*d                      # gradually applied: area under the load-extension line
U_int = (P/A)**2/(2*E)*A*L            # integral of sigma^2/2E over the volume
U_sudden_max = ((2*P/A)**2/(2*E))*A*L # suddenly applied: peak stress 2P/A
print("delta =", d)
print("U gradual  = P^2L/2AE =", U_grad, "| check sigma^2/2E * vol =", U_int)
print("U sudden (peak) = 2P^2L/AE =", U_sudden_max, "| ratio to gradual:", U_sudden_max/U_grad)
print("P*delta = P^2L/AE =", P*d, "(work of a constant force through static extension)")
print("options: A", 2*P*P*L/(A*E), "B", P*P*L/(2*A*E), "C (units wrong)", P*L/(A*A*E), "D", P*P*L/(A*E))
