from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_sset.txt") as f:
    n = int(f.read().strip())

print(pow(2, n, 1_000_000))