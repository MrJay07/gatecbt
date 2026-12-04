# GATE 2015 MN Q61: site constants K and n from two PPV readings
import math
Q = 4 * 500.0                 # max charge per delay: first row, 4 holes x 500 kg
DA, DB = 200.0 - 4.0, 250.0 - 4.0   # 200 m is measured from the free face; row 1 is 4 m behind it
vA, vB = 18.0, 10.0
n = math.log(vA / vB) / math.log(DB / DA)
K = vA * (DA / math.sqrt(Q)) ** n
print("Q =", Q, " DA =", DA, " DB =", DB)
print("SD_A =", round(DA / math.sqrt(Q), 4), " SD_B =", round(DB / math.sqrt(Q), 4))
print("n =", round(n, 4), " K =", round(K, 2))
print("check PPV_B =", round(K * (DB / math.sqrt(Q)) ** -n, 4))
def alt(DA, DB, Q):
    n = math.log(vA / vB) / math.log(DB / DA); return round(n, 4), round(vA * (DA / math.sqrt(Q)) ** n, 1)
print("alt: 200/250 m from face, Q=2000:", alt(200, 250, 2000))
print("alt: row 2 (192/242 m), Q=1900:", alt(192, 242, 1900))
print("alt: total charge 3900 kg:", alt(196, 246, 3900))
for opt, (Ko, no) in {"A": (1002, 3.13), "B": (622, 2.92), "C": (823, 2.59), "D": (1245, 2.99)}.items():
    pa = Ko * (DA / math.sqrt(Q)) ** -no; pb = Ko * (DB / math.sqrt(Q)) ** -no
    print(f"option {opt}: PPV_A = {pa:.2f}, PPV_B = {pb:.2f}, ratio = {(DB/DA)**no:.3f}")
