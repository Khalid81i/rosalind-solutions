from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_eval.txt") as f:
    lines = f.read().strip().split("\n")

n = int(lines[0])
s = lines[1]
gc_array = list(map(float, lines[2].split()))

results = []
for gc in gc_array:
    prob = 1.0
    for ch in s:
        if ch in "GC":
            prob *= gc / 2
        else:
            prob *= (1 - gc) / 2
    expected = prob * (n - len(s) + 1)
    results.append(f"{expected:.3f}")

print(" ".join(results))