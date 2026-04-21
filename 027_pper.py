from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_pper.txt") as f:
    n, k = map(int, f.read().split())

result = 1
for i in range(n, n - k, -1):
    result = (result * i) % 1_000_000

print(result)