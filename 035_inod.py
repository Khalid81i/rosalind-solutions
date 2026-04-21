from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_inod.txt") as f:
    n = int(f.read().strip())

print(n - 2)