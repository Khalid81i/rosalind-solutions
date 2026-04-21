# Rosalind Problem 15: Independent Alleles
# https://rosalind.info/problems/lia/

from pathlib import Path
from math import comb

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_lia.txt") as f:
    k, N = map(int, f.read().split())

trials = 2 ** k
p = 0.25

# P(at least N successes) = 1 - P(fewer than N successes)
prob_fewer = sum(
    comb(trials, i) * (p ** i) * ((1 - p) ** (trials - i))
    for i in range(N)
)

print(f"{1 - prob_fewer:.3f}")