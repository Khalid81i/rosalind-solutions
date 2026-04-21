from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_tran.txt") as f:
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

s1, s2 = seqs[0], seqs[1]
purines = {"A", "G"}
transitions = 0
transversions = 0

for a, b in zip(s1, s2):
    if a == b:
        continue
    if (a in purines) == (b in purines):
        transitions += 1
    else:
        transversions += 1

print(f"{transitions / transversions:.11f}")