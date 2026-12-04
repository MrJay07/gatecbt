# GATE 2013 MN Q27: specific gravity of soil solids by pycnometer
W1, W2, W3, W4 = 20.4, 51.6, 88.6, 70.4
Ws = W2 - W1
Wdisp = Ws - (W3 - W4)
G = Ws / Wdisp
print(f"mass of soil Ws = {Ws:.1f} g")
print(f"W3 - W4 = {W3-W4:.1f} g; displaced water = {Wdisp:.1f} g")
print(f"G = {Ws:.1f}/{Wdisp:.1f} = {G:.4f}")
print(f"wrong: Ws/(W3-W4) = {Ws/(W3-W4):.4f}; (W2-W1)/(W4-W1) = {Ws/(W4-W1):.4f}")
