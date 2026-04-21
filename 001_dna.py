# Rosalind Problem 1: Counting DNA Nucleotides
# https://rosalind.info/problems/dna/

with open("rosalind_dna.txt") as f:
    dna = f.read().strip()

a = dna.count("A")
c = dna.count("C")
g = dna.count("G")
t = dna.count("T")

print(a, c, g, t)