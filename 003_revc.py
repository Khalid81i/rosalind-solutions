# Rosalind Problem 3: Complementing a Strand of DNA
# https://rosalind.info/problems/revc/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_revc.txt") as f:
    dna = f.read().strip()

complement = {"A": "T", "T": "A", "C": "G", "G": "C"}
reverse_complement = "".join(complement[base] for base in reversed(dna))
print(reverse_complement)