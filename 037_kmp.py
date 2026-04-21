from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_kmp.txt") as f:
    data = f.read().strip()

s = "".join(line for line in data.split("\n") if not line.startswith(">"))

n = len(s)
failure = [0] * n
k = 0
for i in range(1, n):
    while k > 0 and s[k] != s[i]:
        k = failure[k - 1]
    if s[k] == s[i]:
        k += 1
    failure[i] = k

print(" ".join(map(str, failure)))
