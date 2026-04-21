from pathlib import Path
from collections import Counter

script_dir = Path(__file__).parent

complement = {"A": "T", "T": "A", "C": "G", "G": "C"}

def rc(s):
    return "".join(complement[b] for b in reversed(s))

def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))

with open(script_dir / "rosalind_corr.txt") as f:
    data = f.read().strip()

reads = []
current = ""
for line in data.split("\n"):
    if line.startswith(">"):
        if current:
            reads.append(current)
        current = ""
    else:
        current += line
if current:
    reads.append(current)

counts = Counter()
for r in reads:
    counts[r] += 1
    counts[rc(r)] += 1

correct = set()
for r in reads:
    if counts[r] >= 2 or counts[rc(r)] >= 2:
        correct.add(r)

incorrect = [r for r in reads if r not in correct]
correct_list = list({r for r in reads if r in correct} | {rc(r) for r in reads if r in correct})

for bad in incorrect:
    for good in correct_list:
        if hamming(bad, good) == 1:
            print(f"{bad}->{good}")
            break