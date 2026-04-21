from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_sseq.txt") as f:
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

s, t = seqs[0], seqs[1]
positions = []
i = 0
for j, ch in enumerate(s):
    if i < len(t) and ch == t[i]:
        positions.append(j + 1)
        i += 1

print(" ".join(map(str, positions)))