# Rosalind Problem 7: Counting Point Mutations
# https://rosalind.info/problems/hamm/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_hamm.txt") as f:
    s, t = f.read().split()

distance = sum(1 for a, b in zip(s, t) if a != b)
print(distance)