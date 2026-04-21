from pathlib import Path
import sys

sys.setrecursionlimit(10000)
script_dir = Path(__file__).parent

with open(script_dir / "rosalind_motz.txt") as f:
    data = f.read().strip()

rna = "".join(line for line in data.split("\n") if not line.startswith(">"))

MOD = 1_000_000
pair = {"A": "U", "U": "A", "G": "C", "C": "G"}
memo = {}

def count(s):
    if len(s) <= 1:
        return 1
    if s in memo:
        return memo[s]
    total = count(s[1:])
    for k in range(1, len(s)):
        if s[k] == pair[s[0]]:
            total += count(s[1:k]) * count(s[k+1:])
    memo[s] = total % MOD
    return memo[s]

print(count(rna))