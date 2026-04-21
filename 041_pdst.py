from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_pdst.txt") as f:
    data = f.read().strip()

seqs = []
current = ""
for line in data.split("\n"):
    if line.startswith(">"):
        if current:
            seqs.append(current)
        current = ""
    else:
        current += line
if current:
    seqs.append(current)

n = len(seqs)
length = len(seqs[0])

for i in range(n):
    row = []
    for j in range(n):
        mismatches = sum(1 for a, b in zip(seqs[i], seqs[j]) if a != b)
        row.append(f"{mismatches / length:.5f}")
    print(" ".join(row))