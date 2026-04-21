# Rosalind Problem 22: RNA Splicing
# https://rosalind.info/problems/splc/

from pathlib import Path

script_dir = Path(__file__).parent

# DNA codon table (T-based, same as we used for ORF)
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

# Parse FASTA preserving input order
with open(script_dir / "rosalind_splc.txt") as f:
    data = f.read().strip()

entries = []
current_label = None
current_seq = ""
for line in data.split("\n"):
    if line.startswith(">"):
        if current_label is not None:
            entries.append(current_seq)
        current_label = line[1:]
        current_seq = ""
    else:
        current_seq += line
entries.append(current_seq)  # don't forget the last one

pre_mrna = entries[0]
introns = entries[1:]

# Splice: remove each intron
spliced = pre_mrna
for intron in introns:
    spliced = spliced.replace(intron, "")

# Translate from position 0, stop at first stop codon
protein = []
for i in range(0, len(spliced) - 2, 3):
    aa = codon_table[spliced[i:i+3]]
    if aa == "*":
        break
    protein.append(aa)

print("".join(protein))