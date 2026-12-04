# GATE 2016 MN Q38 - radial stress midway between two circular openings, hydrostatic field
# p = 5 MPa, a = 2.5 m, centre spacing 10 m, A at 5 m from each centre.
import numpy as np

p, a, d = 5.0, 2.5, 10.0
r = d / 2

# 1) Single-opening Kirsch (hydrostatic): sigma_r = p(1 - a^2/r^2)
sr_single = p * (1 - a**2 / r**2)
st_single = p * (1 + a**2 / r**2)
print("a^2/r^2 =", a**2 / r**2)
print("single opening: sigma_r = %.4f MPa, sigma_t = %.4f MPa" % (sr_single, st_single))

# 2) Superposition of the two single-opening perturbations (radial axes coincide at A)
sr_sup = p * (1 - 2 * a**2 / r**2)
st_sup = p * (1 + 2 * a**2 / r**2)
print("superposition of both openings: sigma_r = %.4f MPa, sigma_t = %.4f MPa" % (sr_sup, st_sup))
print("naive sum 3.75 + 3.75 =", 2 * sr_single)

# 3) Exact plane-elasticity check (Kolosov-Muskhelishvili multipole collocation)
#    far field: all-round stress p (tension sign; linear so the sign carries over)
centres = [-d / 2 + 0j, d / 2 + 0j]
N, M = 30, 240

def potentials(params, z, deriv=0):
    phi = p / 2 * z if deriv == 0 else (p / 2 if deriv == 1 else 0 * z)
    psi = 0 * z
    k = 0
    for c in centres:
        for n in range(1, N + 1):
            A = params[k] + 1j * params[k + 1]
            B = params[k + 2] + 1j * params[k + 3]
            k += 4
            w = z - c
            if deriv == 0:
                phi = phi + A * w**(-n); psi = psi + B * w**(-n)
            elif deriv == 1:
                phi = phi + A * (-n) * w**(-n - 1); psi = psi + B * (-n) * w**(-n - 1)
            else:
                phi = phi + A * n * (n + 1) * w**(-n - 2); psi = psi + B * n * (n + 1) * w**(-n - 2)
    return phi, psi

npar = 4 * N * len(centres)
th = np.linspace(0, 2 * np.pi, M, endpoint=False)
def residual(params):
    out = []
    for hk, c in enumerate(centres):
        t = c + a * np.exp(1j * th)
        phi, psi = potentials(params, t, 0)
        dphi, _ = potentials(params, t, 1)
        f = phi + t * np.conj(dphi) + np.conj(psi)
        f = f - f.mean()          # arbitrary constant per hole
        out.append(np.concatenate([f.real, f.imag]))
    return np.concatenate(out)

r0 = residual(np.zeros(npar))
J = np.empty((r0.size, npar))
for i in range(npar):
    e = np.zeros(npar); e[i] = 1.0
    J[:, i] = residual(e) - r0
sol, *_ = np.linalg.lstsq(J, -r0, rcond=None)
print("max boundary residual:", np.abs(residual(sol)).max())

def stresses(z):
    _, _ = 0, 0
    phi1, psi1 = potentials(sol, z, 1)
    phi2, _ = potentials(sol, z, 2)
    s_sum = 4 * phi1.real
    D = 2 * (np.conj(z) * phi2 + psi1)
    sxx = (s_sum - D.real) / 2
    syy = (s_sum + D.real) / 2
    return sxx, syy

sxx, syy = stresses(np.array([0j]))
print("exact two-hole solution at A: sigma_xx (radial) = %.4f MPa, sigma_yy (tangential) = %.4f MPa" % (sxx[0], syy[0]))
