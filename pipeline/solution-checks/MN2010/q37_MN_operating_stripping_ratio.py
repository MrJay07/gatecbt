# GATE 2010 MN Q37: operating stripping ratio of the cut opened from plane XY
# Read from figure: OB thickness 20 m, coal 10 m, floor width XY->coal toe 30 m,
# berm on coal top (coal crest -> OB toe) 20 m, coal density 1.4 t/m3.
# Face slope angles are NOT printed; a = horizontal run of the coal face (10 m high),
# b = horizontal run of the OB face (20 m high). Per metre of strike:
import math
def sr(a, b):
    coal = 10 * (30 + a / 2)            # m3
    ob = 20 * (30 + a + 20 + b / 2)     # m3
    return coal, ob, ob / (1.4 * coal)
# preferred reading: both faces at 1H:2V (63.4 deg): a = 5 m, b = 10 m
coal, ob, r = sr(5, 10)
print("1H:2V faces (63.4 deg): coal =", coal, "m3 =", round(coal * 1.4, 2), "t; OB =", ob, "m3; SR =", round(r, 4))
for ang in (45, 60, 63.435, 65, 70, 75, 80, 90):
    a = 10 / math.tan(math.radians(ang)); b = 20 / math.tan(math.radians(ang))
    c, o, r = sr(a, b)
    print(f"both faces {ang:6.2f} deg: a={a:5.2f} b={b:5.2f} coal={c:7.2f} m3 OB={o:8.2f} m3 SR={r:.3f}")
# OB face at 45 deg gives 20/7 whatever the coal face
print("OB face 45 deg, any coal face: SR =", round(sr(10, 20)[2], 4), round(sr(0, 20)[2], 4))
# OB face slope run b needed for each option, coal face 60 deg
a60 = 10 / math.tan(math.radians(60))
for opt in (2.32, 2.47, 2.56, 2.64):
    b = (opt * 1.4 * 10 * (30 + a60 / 2) - 20 * (50 + a60)) / 10
    print(f"option {opt}: OB face run needed b = {b:.2f} m (coal face 60 deg)")
