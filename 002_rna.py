# Rosalind Problem 2: Transcribing DNA into RNA
# https://rosalind.info/problems/rna/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / 'rosalind_rna.txt') as f:
    dna = f.read().strip()

rna = dna.replace('T', 'U')
print(rna)
