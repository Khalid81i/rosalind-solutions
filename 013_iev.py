# Rosalind Problem 13: Calculating Expected Offspring
# https://rosalind.info/problems/iev/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_iev.txt") as f:
    counts = list(map(int, f.read().split()))

# Probability of dominant-phenotype offspring for each couple type
probs = [1.0, 1.0, 1.0, 0.75, 0.5, 0.0]

# Expected offspring = 2 children per couple, summed across couple types
expected = 2 * sum(n * p for n, p in zip(counts, probs))

print(f"{expected:.1f}")