from pathlib import Path
from itertools import product

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_kmer.txt") as f:
    data = f.read().strip()

dna = "".join(line for line in data.split("\n") if not line.startswith(">"))

kmers = ["".join(p) for p in product("ACGT", repeat=4)]
counts = [str(sum(1 for i in range(len(dna) - 3) if dna[i:i+4] == k)) for k in kmers]

print(" ".join(counts))