# Rosalind Problem 11: Consensus and Profile
# https://rosalind.info/problems/cons/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_cons.txt") as f:
    data = f.read().strip()

# Parse FASTA (reusing pattern from GC)
sequences = {}
current_label = None
for line in data.split("\n"):
    if line.startswith(">"):
        current_label = line[1:]
        sequences[current_label] = ""
    else:
        sequences[current_label] += line

seqs = list(sequences.values())
length = len(seqs[0])

# Build profile matrix
profile = {base: [0] * length for base in "ACGT"}
for seq in seqs:
    for i, base in enumerate(seq):
        profile[base][i] += 1

# Build consensus: at each position, pick the base with highest count
consensus = []
for i in range(length):
    best_base = max("ACGT", key=lambda b: profile[b][i])
    consensus.append(best_base)

print("".join(consensus))
for base in "ACGT":
    print(f"{base}: " + " ".join(str(profile[base][i]) for i in range(length)))