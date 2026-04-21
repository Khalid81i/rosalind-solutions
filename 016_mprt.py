# Rosalind Problem 16: Finding a Protein Motif
# https://rosalind.info/problems/mprt/

import re
import urllib.request
from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_mprt.txt") as f:
    ids = f.read().split()

# Motif: N, not P, S or T, not P. Lookahead handles overlapping matches.
motif = re.compile(r"(?=(N[^P][ST][^P]))")

for full_id in ids:
    # UniProt accession is the part before any underscore
    accession = full_id.split("_")[0]
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"
    
    with urllib.request.urlopen(url) as response:
        fasta = response.read().decode()
    
    # Drop FASTA header, strip whitespace from every line, join into single sequence
    sequence = "".join(line.strip() for line in fasta.split("\n")[1:])
    
    positions = [m.start() + 1 for m in motif.finditer(sequence)]
    
    if positions:
        print(full_id)
        print(" ".join(map(str, positions)))