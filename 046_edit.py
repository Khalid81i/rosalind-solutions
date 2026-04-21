from pathlib import Path

script_dir = Path(__file__).parent
with open(script_dir / "rosalind_edit.txt") as f:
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
m, n = len(s), len(t)

dp = [[0] * (n + 1) for _ in range(m + 1)]
for i in range(m + 1):
    dp[i][0] = i
for j in range(n + 1):
    dp[0][j] = j

for i in range(1, m + 1):
    for j in range(1, n + 1):
        if s[i-1] == t[j-1]:
            dp[i][j] = dp[i-1][j-1]
        else:
            dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])

print(dp[m][n])