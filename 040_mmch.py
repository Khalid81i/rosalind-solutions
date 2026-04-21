from pathlib import Path
from math import factorial

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_mmch.txt") as f:
    data = f.read().strip()

rna = "".join(line for line in data.split("\n") if not line.startswith(">"))

a = rna.count("A")
u = rna.count("U")
g = rna.count("G")
c = rna.count("C")

au = factorial(max(a, u)) // factorial(max(a, u) - min(a, u))
gc = factorial(max(g, c)) // factorial(max(g, c) - min(g, c))

print(au * gc)