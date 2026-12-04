# GATE 2016 MN Q38 (review) - stresses at A, midway between two circular openings, hydrostatic field.
# Data: p = 5 MPa (all-round compression), a = 2.5 m, centres 10 m apart, A at r = 5 m from each centre.
# Compression is taken positive in the printed results.
import numpy as np

p, a, d = 5.0, 2.5, 10.0
r = d / 2
k = a**2 / r**2
print("a^2/r^2 =", k)

# Single opening (Kirsch, hydrostatic)
print("one opening : radial %.4f, tangential %.4f MPa" % (p * (1 - k), p * (1 + k)))
# Superposition of both openings' perturbations (field counted once)
print("superposed  : radial %.4f, tangential %.4f MPa" % (p * (1 - 2 * k), p * (1 + 2 * k)))
# Adding the two single-opening radial stresses (field counted twice) - the error that also lands on 7.5
print("3.75 + 3.75 : %.4f MPa  (coincides with the superposed tangential stress because a^2/r^2 = 1/4)" % (2 * p * (1 - k)))

# Exact plane-elasticity solution, independent implementation:
# Kolosov-Muskhelishvili potentials phi, psi (tension positive), far field sigma_xx = sigma_yy = -p.
# phi = -p z/2 + sum_c sum_n A_cn (z-c)^-n ;  psi = sum_c sum_n B_cn (z-c)^-n
# traction-free hole c:  phi + z conj(phi') + conj(psi) = K_c (complex constant per hole, solved for).
def solve(N, M=200):
    cs = [-d / 2, d / 2]
    th = np.linspace(0, 2 * np.pi, M, endpoint=False)
    cols, rhs = [], []
    # unknowns: for each hole c, n: Re A, Im A, Re B, Im B ; then Re K, Im K for each hole
    nun = 4 * N * 2 + 4
    rows_re, rows_im, b_re, b_im = [], [], [], []
    for hc, c in enumerate(cs):
        t = c + a * np.exp(1j * th)
        Re = np.zeros((M, nun)); Im = np.zeros((M, nun))
        j = 0
        for c2 in cs:
            w = t - c2
            for n in range(1, N + 1):
                f_A = w**(-n) + t * np.conj(-n * w**(-n - 1))      # contribution of A (complex coeff)
                f_Ai = 1j * w**(-n) + t * np.conj(1j * (-n) * w**(-n - 1))
                f_B = np.conj(w**(-n))
                f_Bi = np.conj(1j * w**(-n))
                for col, f in zip(range(j, j + 4), (f_A, f_Ai, f_B, f_Bi)):
                    Re[:, col] = f.real; Im[:, col] = f.imag
                j += 4
        # minus the constant K_c
        Re[:, 8 * N + 2 * hc] = -1.0
        Im[:, 8 * N + 2 * hc + 1] = -1.0
        f0 = -p / 2 * t + t * np.conj(-p / 2 + 0 * t)              # far-field part: -p t
        rows_re.append(Re); rows_im.append(Im)
        b_re.append(-f0.real); b_im.append(-f0.imag)
    Amat = np.vstack(rows_re + rows_im)
    bvec = np.concatenate(b_re + b_im)
    x, *_ = np.linalg.lstsq(Amat, bvec, rcond=None)
    res = np.abs(Amat @ x - bvec).max()

    def stress(z):
        dphi = -p / 2 + 0j; d2phi = 0j; dpsi = 0j
        j = 0
        for c2 in cs:
            w = z - c2
            for n in range(1, N + 1):
                A = x[j] + 1j * x[j + 1]; B = x[j + 2] + 1j * x[j + 3]; j += 4
                dphi += A * (-n) * w**(-n - 1)
                d2phi += A * n * (n + 1) * w**(-n - 2)
                dpsi += B * (-n) * w**(-n - 1)
        s = 4 * dphi.real
        D = 2 * (np.conj(z) * d2phi + dpsi)
        sxx = (s - D.real) / 2; syy = (s + D.real) / 2
        return -sxx, -syy   # compression positive
    return res, stress

for N in (10, 20, 30):
    res, stress = solve(N)
    sxx, syy = stress(0j)
    # check: hole wall next to A (x = -2.5) must have zero radial stress
    w_xx, w_yy = stress(-d / 2 + a + 0j)
    print("exact, N=%2d: residual %.1e | at A: radial (xx) %.4f, tangential (yy) %.4f MPa | wall: sxx %.2e, syy %.4f"
          % (N, res, sxx, syy, w_xx, w_yy))
