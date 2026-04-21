from pathlib import Path

script_dir = Path(__file__).parent

def overlap(a, b, min_len):
    start = 0
    while True:
        start = a.find(b[:min_len], start)
        if start == -1:
            return 0
        if b.startswith(a[start:]):
            return len(a) - start
        start += 1

with open(script_dir / "rosalind_long.txt") as f:
    data = f.read().strip()

reads = []
current = ""
for line in data.split("\n"):
    if line.startswith(">"):
        if current:
            reads.append(current)
        current = ""
    else:
        current += line
if current:
    reads.append(current)

min_overlap = min(len(r) for r in reads) // 2 + 1

while len(reads) > 1:
    best_o, best_i, best_j = 0, 0, 0
    for i in range(len(reads)):
        for j in range(len(reads)):
            if i == j:
                continue
            o = overlap(reads[i], reads[j], min_overlap)
            if o > best_o:
                best_o, best_i, best_j = o, i, j
    merged = reads[best_i] + reads[best_j][best_o:]
    for idx in sorted([best_i, best_j], reverse=True):
        reads.pop(idx)
    reads.append(merged)

print(reads[0])