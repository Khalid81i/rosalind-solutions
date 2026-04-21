# Rosalind Problem 23: Enumerating k-mers Lexicographically
# https://rosalind.info/problems/lexf/

from pathlib import Path
from itertools import product

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_lexf.txt") as f:
    lines = f.read().strip().split("\n")

alphabet = lines[0].split()
n = int(lines[1])

for combo in product(alphabet, repeat=n):
    print("".join(combo))