# GATE 2014 MN Q42 (review): direct rope haulage power, and a search for any reading that gives the key (C) 350.10 kW.
import itertools, math

opts = {"A": 345.50, "B": 348.60, "C": 350.10, "D": 365.50}
g, v = 9.81, 9 * 1000 / 3600           # 9 km/h = 2.5 m/s
W = 8 * (1000 + 500)                    # 8 tubs x (1.0 t coal + 500 kg tare) = 12 000 kg
wL = 1.5 * 500                          # rope 750 kg
mu1, mu2 = 1 / 60, 1 / 10

def pull(s, c, rope_mu=mu2, tub_mu=mu1):
    return W * (s + tub_mu * c) + wL * (s + rope_mu * c)   # kgf

s, c = 1 / 6, math.sqrt(35 / 36)
th = math.atan(1 / 6)
T = pull(s, c)
P = T * g * v / 1000
print(f"tubs {W*(s+mu1*c):.2f} kgf, rope {wL*(s+mu2*c):.2f} kgf, pull {T:.2f} kgf = {T*g/1000:.3f} kN; power {P:.2f} kW")
print(f"tan reading: {pull(math.sin(th), math.cos(th))*g*v/1000:.2f} kW; cos = 1: {pull(s, 1)*g*v/1000:.2f} kW")

# hard ceiling: the largest possible pull for ANY inclination is W*sqrt(1+mu1^2) + wL*sqrt(1+mu2^2)
Tmax = W * math.hypot(1, mu1) + wL * math.hypot(1, mu2)
print(f"ceiling over every inclination: pull {Tmax:.1f} kgf -> {Tmax*g*v/1000:.2f} kW (vertical lift alone {(W+wL)*g*v/1000:.2f} kW)")
for k, o in opts.items():
    need = o * 1000 / (g * v)
    print(f"({k}) {o} kW needs a pull of {need:.0f} kgf at 2.5 m/s ({need/(W+wL):.3f} x the whole 12 750 kg hauled); ratio to {P:.2f} kW = {o/P:.3f}")

# what a factor of 6 (speed taken as 15 m/s, i.e. 9 x 5/3 instead of 9 x 5/18) would give
for name, (ss, cc) in {"sin 1/6": (s, c), "tan 1/6": (math.sin(th), math.cos(th)), "sin 1/6, cos 1": (s, 1.0)}.items():
    P15 = pull(ss, cc) * g * 15 / 1000
    near = min(opts, key=lambda k: abs(opts[k] - P15))
    print(f"speed 15 m/s, {name}: {P15:.2f} kW, nearest option ({near}) {opts[near]}")

# exhaustive search over standard variants: which give an option to within 0.05 kW?
grads = {"sin": (s, c), "tan": (math.sin(th), math.cos(th)), "sin,cos=1": (s, 1.0)}
ropes = {"rope mu 1/10": mu2, "rope mu 1/60": mu1, "rope no friction": 0.0}
speeds = {"2.5 m/s": 2.5, "15 m/s": 15.0}
units = {"g=9.81": 9.81, "g=10": 10.0, "kgf (no g) x m/min": None}
hits = []
for (gn, (ss, cc)), (rn, rm), (vn, vv), (un, gg) in itertools.product(grads.items(), ropes.items(), speeds.items(), units.items()):
    TT = pull(ss, cc, rope_mu=rm)
    PP = TT * 150 / 1000 if gg is None else TT * gg * vv / 1000
    if gg is None and vn != "2.5 m/s":
        continue
    for k, o in opts.items():
        if abs(PP - o) < 0.05:
            hits.append((k, round(PP, 3), gn, rn, vn, un))
print("exact (+/-0.05 kW) reproductions of an option:", hits if hits else "none")
