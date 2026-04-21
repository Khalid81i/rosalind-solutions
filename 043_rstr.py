from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_rstr.txt") as f:
    lines = f.read().strip().split("\n")

n, gc = lines[0].split()
n = int(n)
gc = float(gc)
s = lines[1]

prob = 1.0
for ch in s:
    if ch in "GC":
        prob *= gc / 2
    else:
        prob *= (1 - gc) / 2

print(f"{1 - (1 - prob) ** n:.3f}")