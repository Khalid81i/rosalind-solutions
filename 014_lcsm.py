# Rosalind Problem 14: Finding a Shared Motif
# https://rosalind.info/problems/lcsm/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_lcsm.txt") as f:
    data = f.read().strip()

# Parse FASTA
sequences = {}
current_label = None
for line in data.split("\n"):
    if line.startswith(">"):
        current_label = line[1:]
        sequences[current_label] = ""
    else:
        sequences[current_label] += line

seqs = list(sequences.values())
shortest = min(seqs, key=len)
others = [s for s in seqs if s is not shortest]

# Try substring lengths from longest to shortest
for length in range(len(shortest), 0, -1):
    for start in range(len(shortest) - length + 1):
        candidate = shortest[start:start + length]
        if all(candidate in other for other in others):
            print(candidate)
            exit()