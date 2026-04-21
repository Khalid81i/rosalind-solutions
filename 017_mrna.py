# Rosalind Problem 17: Inferring mRNA from Protein
# https://rosalind.info/problems/mrna/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_mrna.txt") as f:
    protein = f.read().strip()

# Number of codons coding for each amino acid (standard genetic code)
codon_count = {
    "F": 2, "L": 6, "S": 6, "Y": 2, "C": 2, "W": 1,
    "P": 4, "H": 2, "Q": 2, "R": 6, "I": 3, "M": 1,
    "T": 4, "N": 2, "K": 2, "V": 4, "A": 4, "D": 2,
    "E": 2, "G": 4,
}

MOD = 1_000_000

total = 1
for aa in protein:
    total = (total * codon_count[aa]) % MOD

# Account for 3 possible stop codons
total = (total * 3) % MOD

print(total)