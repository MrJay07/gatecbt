# GATE 2021 MN Q35 - lim x->inf ( x sqrt(x^2+b^2) - sqrt(x^4+b^4) )
from decimal import Decimal, getcontext
getcontext().prec = 60
b = Decimal(3)
for x in [Decimal(10), Decimal(1000), Decimal(10**6)]:
    val = x * (x * x + b * b).sqrt() - (x ** 4 + b ** 4).sqrt()
    print("b=3, x=%s : %s" % (x, +val.quantize(Decimal("1.000000"))))
print("b^2/2 = %s" % (b * b / 2))
