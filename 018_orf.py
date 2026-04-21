# Rosalind Problem 18: Open Reading Frames
# https://rosalind.info/problems/orf/

from pathlib import Path

script_dir = Path(__file__).parent

codon_table = {
    "TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L",
    "TCT": "S", "TCC": "S", "TCA": "S", "TCG": "S",
    "TAT": "Y", "TAC": "Y", "TAA": "*", "TAG": "*",
    "TGT": "C", "TGC": "C", "TGA": "*", "TGG": "W",
    "CTT": "L", "CTC": "L", "CTA": "L", "CTG": "L",
    "CCT": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "CAT": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "CGT": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "ATT": "I", "ATC": "I", "ATA": "I", "ATG": "M",
    "ACT": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "AAT": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "AGT": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GTT": "V", "GTC": "V", "GTA": "V", "GTG": "V",
    "GCT": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "GAT": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "GGT": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}

complement = {"A": "T", "T": "A", "C": "G", "G": "C"}

def reverse_complement(seq):
    return "".join(complement[b] for b in reversed(seq))

def find_proteins(dna):
    """Find all ORF-derived proteins in a single strand, across all 3 frames."""
    proteins = set()
    for frame in range(3):
        # For every AUG (ATG in DNA) in this frame, translate until stop
        i = frame
        while i <= len(dna) - 3:
            codon = dna[i:i+3]
            if codon == "ATG":
                # Start translating from here
                protein = []
                j = i
                while j <= len(dna) - 3:
                    c = dna[j:j+3]
                    aa = codon_table.get(c)
                    if aa is None:
                        break
                    if aa == "*":
                        proteins.add("".join(protein))
                        break
                    protein.append(aa)
                    j += 3
                # If we fell off the end without hitting a stop, discard (no add)
            i += 3
    return proteins

# Parse FASTA (single sequence expected)
with open(script_dir / "rosalind_orf.txt") as f:
    data = f.read().strip()

lines = data.split("\n")
dna = "".join(line for line in lines if not line.startswith(">"))

# All proteins from forward strand + reverse complement
all_proteins = find_proteins(dna) | find_proteins(reverse_complement(dna))

for p in all_proteins:
    print(p)