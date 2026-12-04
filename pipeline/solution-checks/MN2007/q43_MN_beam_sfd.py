# Q43: beam 3 m, pin at x=0, roller at x=3; 10 kN down at x=1, 5 kN up at x=2
# moments about A: RB*3 - 10*1 + 5*2 = 0
RB = (10*1 - 5*2)/3
RA = 10 - 5 - RB
print(f"RA = {RA:.2f} kN (up), RB = {RB:.2f} kN")
for x0, x1 in [(0,1),(1,2),(2,3)]:
    xm = (x0+x1)/2
    V = RA - (10 if xm > 1 else 0) + (5 if xm > 2 else 0)
    print(f"V on {x0}-{x1} m = {V:+.1f} kN")
