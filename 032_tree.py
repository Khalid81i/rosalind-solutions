from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_tree.txt") as f:
    lines = f.read().strip().split("\n")

n = int(lines[0])
edges = len(lines) - 1
print(n - 1 - edges)