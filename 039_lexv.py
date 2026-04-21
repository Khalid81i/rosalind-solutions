from pathlib import Path
from itertools import product

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_lexv.txt") as f:
    lines = f.read().strip().split("\n")

alphabet = lines[0].split()
n = int(lines[1])
order = {ch: i for i, ch in enumerate(alphabet)}

results = []
for length in range(1, n + 1):
    for combo in product(alphabet, repeat=length):
        results.append("".join(combo))

results.sort(key=lambda s: [order[ch] for ch in s])

for r in results:
    print(r)