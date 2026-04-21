# Rosalind Problem 4: Rabbits and Recurrence Relations
# https://rosalind.info/problems/fib/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_fib.txt") as f:
    n, k = map(int, f.read().split())

a, b = 1, 1
for _ in range(n - 2):
    a, b = b, b + k * a
print(b)