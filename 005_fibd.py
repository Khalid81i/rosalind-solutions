# Rosalind Problem 5: Mortal Fibonacci Rabbits
# https://rosalind.info/problems/fibd/

from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_fibd.txt") as f:
    n, m = map(int, f.read().split())

# ages[i] = number of pairs aged i months
ages = [0] * m
ages[0] = 1  # start with 1 newborn pair

for _ in range(n - 1):
    newborns = sum(ages[1:])      # all mature pairs produce one pair each
    ages = [newborns] + ages[:-1]  # age everyone by 1, oldest group dies

print(sum(ages))