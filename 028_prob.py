from pathlib import Path
from math import log10

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_prob.txt") as f:
    lines = f.read().strip().split("\n")

s = lines[0]
gc_array = list(map(float, lines[1].split()))

gc_count = s.count("G") + s.count("C")
at_count = len(s) - gc_count

results = []
for gc in gc_array:
    log_prob = gc_count * log10(gc / 2) + at_count * log10((1 - gc) / 2)
    results.append(f"{log_prob:.3f}")

print(" ".join(results))