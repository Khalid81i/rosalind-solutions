from pathlib import Path
from itertools import permutations, product
from math import factorial

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_sign.txt") as f:
    n = int(f.read().strip())

total = factorial(n) * (2 ** n)
print(total)

for perm in permutations(range(1, n + 1)):
    for signs in product([1, -1], repeat=n):
        print(" ".join(str(p * s) for p, s in zip(perm, signs)))