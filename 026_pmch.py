from pathlib import Path
from math import factorial

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_pmch.txt") as f:
    data = f.read().strip().split("\n")

rna = "".join(line for line in data if not line.startswith(">"))
print(factorial(rna.count("A")) * factorial(rna.count("G")))