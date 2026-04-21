from pathlib import Path
from sys import setrecursionlimit

setrecursionlimit(10000)
script_dir = Path(__file__).parent

with open(script_dir / "rosalind_cat.txt") as f:
    data = f.read().strip().split("\n")

rna = "".join(line for line in data if not line.startswith(">"))

MOD = 1_000_000
pair = {"A": "U", "U": "A", "G": "C", "C": "G"}
memo = {}

def count(s):
    if len(s) == 0:
        return 1
    if s in memo:
        return memo[s]
    total = 0
    first = s[0]
    for k in range(1, len(s), 2):
        if s[k] == pair[first]:
            left = s[1:k]
            right = s[k+1:]
            if left.count("A") == left.count("U") and left.count("G") == left.count("C"):
                total = (total + count(left) * count(right)) % MOD
    memo[s] = total
    return total

if rna.count("A") != rna.count("U") or rna.count("G") != rna.count("C"):
    print(0)
else:
    print(count(rna))