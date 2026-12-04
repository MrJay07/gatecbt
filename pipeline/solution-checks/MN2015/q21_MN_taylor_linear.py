# GATE 2015 MN Q21: f(0)=2, f'(0)=4; first-order Taylor estimate of f(0.5)
f0, fp0, h = 2.0, 4.0, 0.5
print("f(0.5) ~ f(0) + h f'(0) =", f0 + h * fp0)
print("mistake (h not applied, f0 + f'(0)):", f0 + fp0)
