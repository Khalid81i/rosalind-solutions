# Rosalind Problem 10: Finding a Motif in DNA
# https://rosalind.info/problems/subs/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_subs.txt") as f:
    s, t = f.read().split()

positions = []
for i in range(len(s) - len(t) + 1):
    if s[i:i+len(t)] == t:
        positions.append(i + 1)  # 1-based indexing for Rosalind

print(" ".join(map(str, positions)))