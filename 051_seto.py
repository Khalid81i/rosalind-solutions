from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_seto.txt") as f:
    lines = f.read().strip().split("\n")

n = int(lines[0])
a = eval(lines[1])
b = eval(lines[2])
universe = set(range(1, n + 1))

print(a | b)
print(a & b)
print(a - b)
print(b - a)
print(universe - a)
print(universe - b)