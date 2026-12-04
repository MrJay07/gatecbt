# GATE 2012 GA Q63: primes p = 1 (mod 4) as sums of two squares (brute-force check)
import math
def isprime(n): return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))
ok = True
for p in range(2, 500):
    if isprime(p) and p % 4 == 1:
        reps = [(a, int(math.isqrt(p - a*a))) for a in range(1, int(p**0.5) + 1) if math.isqrt(p - a*a)**2 == p - a*a and p - a*a > 0]
        if not reps: ok = False
        if p < 60: print(p, reps[:1])
print("every prime = 1 mod 4 below 500 is a sum of two squares:", ok)
cubes = [p for p in range(2, 200) if isprime(p) and p % 4 == 1 and any(round((p - a**3) ** (1/3)) ** 3 == p - a**3 for a in range(1, 7) if p - a**3 > 0)]
print("such primes below 200 that are sums of two cubes:", cubes)
