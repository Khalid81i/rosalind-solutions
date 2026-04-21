# Rosalind Problem 21: Locating Restriction Sites
# https://rosalind.info/problems/revp/

from pathlib import Path

script_dir = Path(__file__).parent

complement = {"A": "T", "T": "A", "C": "G", "G": "C"}

def reverse_complement(seq):
    return "".join(complement[b] for b in reversed(seq))

# Parse FASTA (single sequence)
with open(script_dir / "rosalind_revp.txt") as f:
    data = f.read().strip()

lines = data.split("\n")
dna = "".join(line for line in lines if not line.startswith(">"))

# Scan every substring of length 4..12 at every position
for i in range(len(dna)):
    for length in range(4, 13):
        if i + length > len(dna):
            break
        sub = dna[i:i + length]
        if sub == reverse_complement(sub):
            print(i + 1, length)  # 1-based position