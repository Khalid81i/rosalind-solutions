# Rosalind Problem 12: Overlap Graphs
# https://rosalind.info/problems/grph/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_grph.txt") as f:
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

k = 3  # overlap length for O_3

# For every ordered pair (s, t) with s != t, check if suffix of s matches prefix of t
for label_s, seq_s in sequences.items():
    for label_t, seq_t in sequences.items():
        if label_s == label_t:
            continue
        if seq_s[-k:] == seq_t[:k]:
            print(label_s, label_t)