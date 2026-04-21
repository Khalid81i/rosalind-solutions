# Rosalind Problem 8: Mendel's First Law
# https://rosalind.info/problems/iprb/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_iprb.txt") as f:
    k, m, n = map(int, f.read().split())

total = k + m + n

# P(both recessive offspring) summed over pairing types
# Order matters for picking (parent 1 then parent 2), so count ordered pairs
p_recessive = (
    (n / total) * ((n - 1) / (total - 1)) * 1.0        # aa + aa -> 100% aa
  + (n / total) * (m / (total - 1)) * 0.5              # aa + Aa -> 50% aa
  + (m / total) * (n / (total - 1)) * 0.5              # Aa + aa -> 50% aa
  + (m / total) * ((m - 1) / (total - 1)) * 0.25       # Aa + Aa -> 25% aa
)

p_dominant = 1 - p_recessive
print(f"{p_dominant:.5f}")