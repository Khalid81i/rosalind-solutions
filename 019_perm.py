# Rosalind Problem 19: Enumerating Gene Orders
# https://rosalind.info/problems/perm/

from pathlib import Path
from itertools import permutations
from math import factorial

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_perm.txt") as f:
    n = int(f.read().strip())

print(factorial(n))
for p in permutations(range(1, n + 1)):
    print(" ".join(map(str, p)))