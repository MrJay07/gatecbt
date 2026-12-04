# GATE 2016 MN Q37 - strain in x by generalised Hooke's law (compression positive)
E, nu = 2000.0, 0.25           # MPa
sx, sy, sz = 5.0, 8.0, 10.0    # MPa
ex = (sx - nu * (sy + sz)) / E
print("eps_x = %.6f = %.4f mm/m" % (ex, ex * 1000))
print("mistake - no Poisson: %.4f mm/m; Poisson added: %.4f mm/m" % (sx / E * 1000, (sx + nu * (sy + sz)) / E * 1000))
# alternative reading: rigid fixed plates -> eps_z = 0 (10 MPa ignored)
szc = nu * (sx + sy)
ex2 = (sx - nu * (sy + szc)) / E
print("if eps_z = 0: sigma_z = %.4f MPa, eps_x = %.4f mm/m" % (szc, ex2 * 1000))
