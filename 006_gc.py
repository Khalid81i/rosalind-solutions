# Rosalind Problem 6: Computing GC Content
# https://rosalind.info/problems/gc/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_gc.txt") as f:
    data = f.read().strip()

sequences = {}
current_label = None
for line in data.split("\n"):
    if line.startswith(">"):
        current_label = line[1:]
        sequences[current_label] = ""
    else:
        sequences[current_label] += line

def gc_content(seq):
    return (seq.count("G") + seq.count("C")) / len(seq) * 100

best_label = max(sequences, key=lambda k: gc_content(sequences[k]))
print(best_label)
print(f"{gc_content(sequences[best_label]):.6f}")