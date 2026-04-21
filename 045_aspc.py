from pathlib import Path
from math import comb

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_aspc.txt") as f:
    n, m = map(int, f.read().split())

MOD = 1_000_000
total = sum(comb(n, k) for k in range(m, n + 1)) % MOD
print(total)