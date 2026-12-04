# GATE 2013 MN Q16: arrangements of the letters of MINING
from itertools import permutations
from math import factorial
word = "MINING"
formula = factorial(6) // (factorial(2) * factorial(2))
brute = len(set(permutations(word)))
print(f"6!/(2!2!) = {formula}; brute force distinct = {brute}")
print(f"6!/2! = {factorial(6)//2}; 6! = {factorial(6)}")
